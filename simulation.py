#!/usr/bin/env python3
"""
simulation.py

Full-speed end-to-end simulation of the 3-channel semen electrochemical sensor.

Input:  three time-varying sensor currents (WE1/WE2/WE3) in nA.
Output: 12-bit ADC value, converted current, and calibrated concentration
        for each channel, streamed as CSV strings over the virtual USART.

The script writes an MP4 video (`simulation.mp4`) at original speed and a
CSV log (`simulation_log.csv`).
"""

import math
import os
import random
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------------------------
# Sensor / circuit parameters
# ---------------------------------------------------------------------------
V_REF = 2.5          # V, from ADR4525
VDD = 3.3            # V
ADC_MAX = 4095
TIA_GAIN = 350e3     # 350 kOhm

# Channel calibration: I = sensitivity * concentration
CH_NAMES = ["CH1 Fructose (mM)", "CH2 Glucose (mM)", "CH3 Zn (mg/dL)"]
SLOPES = [50e-9, 20e-9, 10e-9]   # A per unit concentration
PHASE = [0.0, 2.0, 4.0]
NOISE = 5e-9         # A rms

FPS = 10
DURATION = 30        # seconds
N_FRAMES = FPS * DURATION
WINDOW = 100

OUTPUT_DIR = "."
FRAMES_DIR = os.path.join(OUTPUT_DIR, "frames")
os.makedirs(FRAMES_DIR, exist_ok=True)


def generate_current(t, ch):
    """Synthetic sensor current for channel ch at time t (seconds)."""
    base = 150e-9 + 80e-9 * math.sin(0.3 * t + PHASE[ch])
    if ch == 2:
        # Zinc pulse
        if 10.0 < t < 15.0:
            base += 200e-9
    # random walk drift
    drift = 10e-9 * math.sin(0.05 * t * (ch + 1))
    noise = random.gauss(0, NOISE)
    return max(base + drift + noise, 0.0)


def circuit_adc(current):
    """Convert sensor current to 12-bit ADC reading through TIA + ADC."""
    vout = V_REF + current * TIA_GAIN
    vout = max(0.0, min(vout, VDD))
    return int(round(vout / VDD * ADC_MAX))


def compute_concentration(current, slope):
    """Linear calibration."""
    return max(current / slope, 0.0)


def main():
    fig, axes = plt.subplots(2, 3, figsize=(14, 8))
    fig.suptitle("3-Channel Semen Electrochemical Sensor Simulation", fontsize=14)

    for ax, name in zip(axes[0], CH_NAMES):
        ax.set_title(name.replace("CH1 ", "").replace("CH2 ", "").replace("CH3 ", ""))
        ax.set_ylabel("Input current (nA)")
        ax.set_xlabel("Time (s)")

    for ax, name in zip(axes[1], CH_NAMES):
        ax.set_title(f"Output: {name}")
        ax.set_ylabel("Concentration")
        ax.set_xlabel("Time (s)")

    lines_i = [ax.plot([], [], lw=1.5)[0] for ax in axes[0]]
    lines_c = [ax.plot([], [], lw=1.5)[0] for ax in axes[1]]

    # Serial-terminal-like text panel
    text_ax = fig.add_axes([0.08, 0.01, 0.85, 0.08])
    text_ax.axis("off")
    serial_text = text_ax.text(0.0, 0.5, "", fontfamily="monospace",
                                fontsize=9, verticalalignment="center",
                                color="darkgreen")

    times = []
    currents = [[] for _ in range(3)]
    concs = [[] for _ in range(3)]
    serial_lines = []

    csv_path = os.path.join(OUTPUT_DIR, "simulation_log.csv")
    with open(csv_path, "w", encoding="utf-8") as csv:
        csv.write("time,ch,adc,current_A,concentration\n")

        t0 = time.time()
        for frame in range(N_FRAMES):
            t = frame / FPS
            times.append(t)
            this_frame_lines = []

            for ch in range(3):
                cur = generate_current(t, ch)
                adc = circuit_adc(cur)
                conc = compute_concentration(cur, SLOPES[ch])

                currents[ch].append(cur * 1e9)  # nA for plot
                concs[ch].append(conc)

                line = f"CH{ch+1},ADC={adc:4d},I={cur:.3e}A,C={conc:.4f}"
                this_frame_lines.append(line)
                csv.write(f"{t:.2f},{ch+1},{adc},{cur:.6e},{conc:.6f}\n")

            # update serial buffer
            serial_lines.extend(this_frame_lines)
            serial_lines = serial_lines[-5:]
            serial_text.set_text("\n".join(serial_lines))

            # plot data
            start = max(0, len(times) - WINDOW)
            x = np.array(times[start:])
            for ch in range(3):
                y_i = np.array(currents[ch][start:])
                y_c = np.array(concs[ch][start:])
                lines_i[ch].set_data(x, y_i)
                lines_c[ch].set_data(x, y_c)

                axes[0, ch].relim()
                axes[0, ch].autoscale_view()
                axes[1, ch].relim()
                axes[1, ch].autoscale_view()

            fig.canvas.draw()
            fig.canvas.flush_events()
            frame_path = os.path.join(FRAMES_DIR, f"frame_{frame:04d}.png")
            fig.savefig(frame_path, dpi=100)

            # keep real-time pace
            elapsed = time.time() - t0
            target = (frame + 1) / FPS
            if elapsed < target:
                time.sleep(target - elapsed)

    plt.close(fig)
    print(f"Generated {N_FRAMES} frames in {FRAMES_DIR}")
    print(f"CSV log: {csv_path}")

    # assemble video with ffmpeg
    mp4_path = os.path.join(OUTPUT_DIR, "simulation.mp4")
    ffmpeg = [
        "ffmpeg", "-y", "-framerate", str(FPS),
        "-i", os.path.join(FRAMES_DIR, "frame_%04d.png"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-crf", "23", mp4_path,
    ]
    import subprocess
    subprocess.run(ffmpeg, check=True)
    print(f"Video: {mp4_path}")


if __name__ == "__main__":
    main()
