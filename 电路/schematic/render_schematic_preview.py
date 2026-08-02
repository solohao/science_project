#!/usr/bin/env python3
"""Render a JLCEDA Standard schematic JSON to a PNG preview."""

import json
import math
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams['font.family'] = 'sans-serif'
matplotlib.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Liberation Sans', 'Arial']
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, FancyBboxPatch
from matplotlib.lines import Line2D


def parse_color(c: str) -> str:
    if not c or c.lower() == "none":
        return "none"
    return c


def draw_pl(ax, parts, xoff=0, yoff=0):
    pts = parts[1].split()
    xs = [float(pts[i]) + xoff for i in range(0, len(pts), 2)]
    ys = [float(pts[i]) + yoff for i in range(1, len(pts), 2)]
    color = parse_color(parts[2])
    lw = float(parts[3]) if len(parts) > 3 else 1
    ax.add_line(Line2D(xs, ys, color=color, linewidth=lw, solid_capstyle="round"))


def draw_r(ax, parts, xoff=0, yoff=0):
    x, y, w, h = float(parts[1]) + xoff, float(parts[2]) + yoff, float(parts[5]), float(parts[6])
    color = parse_color(parts[7]) if len(parts) > 7 else "#000000"
    lw = float(parts[8]) if len(parts) > 8 else 1
    style = parts[9] if len(parts) > 9 else "0"
    fill = parse_color(parts[10]) if len(parts) > 10 else "none"
    ls = "--" if style == "1" else "-"
    fc = "none" if fill == "none" else fill
    patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0",
                           facecolor=fc, edgecolor=color, linewidth=lw, linestyle=ls)
    ax.add_patch(patch)


def draw_e(ax, parts, xoff=0, yoff=0):
    cx, cy, rx, ry = float(parts[1]) + xoff, float(parts[2]) + yoff, float(parts[3]), float(parts[4])
    color = parse_color(parts[5]) if len(parts) > 5 else "#000000"
    lw = float(parts[6]) if len(parts) > 6 else 1
    fill = parse_color(parts[8]) if len(parts) > 8 else "none"
    fc = "none" if fill == "none" else fill
    ax.add_patch(Ellipse((cx, cy), rx * 2, ry * 2, facecolor=fc, edgecolor=color, linewidth=lw))


def parse_path(d: str):
    """Parse a tiny subset: M/L only, absolute."""
    pts = []
    nums = re.findall(r"[ML]\s*(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)", d)
    for x, y in nums:
        pts.append((float(x), float(y)))
    return pts


def draw_p(ax, s: str, xoff=0, yoff=0):
    segs = s.split("^^")
    header = segs[0].split("~")
    try:
        px, py = float(header[4]) + xoff, float(header[5]) + yoff
        ax.plot(px, py, "o", color="#880000", markersize=2)
    except Exception:
        pass
    for seg in segs[2:]:
        if not seg:
            continue
        # remove leading visibility flag
        sub = seg
        if re.match(r"^[01]~", sub):
            sub = sub[2:]
        if sub.strip().upper().startswith("M"):
            pts = parse_path(sub.split("~")[0])
            if len(pts) >= 2:
                xs = [p[0] + xoff for p in pts]
                ys = [p[1] + yoff for p in pts]
                ax.add_line(Line2D(xs, ys, color="#880000", linewidth=1))


def draw_t(ax, s: str, xoff=0, yoff=0):
    parts = s.split("~")
    if len(parts) < 7:
        return
    try:
        x, y = float(parts[2]) + xoff, float(parts[3]) + yoff
        color = parse_color(parts[5])
        font = parts[6]
        size = 9
        if len(parts) > 7 and parts[7]:
            m = re.search(r"(\d+)(?:pt|px)?", parts[7])
            if m:
                size = int(m.group(1))
        # find comment text
        if "comment" in parts:
            idx = parts.index("comment")
            text = parts[idx + 1] if idx + 1 < len(parts) else ""
            if text:
                ax.text(x, y, text, color=color, fontsize=size,
                        verticalalignment="center",
                        clip_on=True)
    except Exception:
        pass


def draw_n(ax, s: str, xoff=0, yoff=0):
    parts = s.split("~")
    if len(parts) < 8:
        return
    try:
        x, y = float(parts[1]) + xoff, float(parts[2]) + yoff
        color = parse_color(parts[4])
        name = parts[5]
        ax.plot(x, y, "o", color=color, markersize=2)
        if len(parts) > 8:
            tx, ty = float(parts[8]) + xoff, float(parts[9]) + yoff
            ax.text(tx, ty, name, color=color, fontsize=7,
                    verticalalignment="center", clip_on=True)
    except Exception:
        pass


def draw_w(ax, s: str, xoff=0, yoff=0):
    parts = s.split("~")
    nums = parts[1].split()
    x1, y1, x2, y2 = [float(n) for n in nums[:4]]
    color = parse_color(parts[2]) if len(parts) > 2 else "#008800"
    ax.add_line(Line2D([x1 + xoff, x2 + xoff], [y1 + yoff, y2 + yoff], color=color, linewidth=1))


def draw_shape(ax, s: str, xoff=0, yoff=0):
    if not s:
        return
    parts = s.split("~")
    cmd = parts[0]
    if cmd == "PL":
        draw_pl(ax, parts, xoff, yoff)
    elif cmd == "R":
        draw_r(ax, parts, xoff, yoff)
    elif cmd == "E":
        draw_e(ax, parts, xoff, yoff)
    elif cmd == "P":
        draw_p(ax, s, xoff, yoff)
    elif cmd == "T":
        draw_t(ax, s, xoff, yoff)
    elif cmd == "N":
        draw_n(ax, s, xoff, yoff)
    elif cmd == "W":
        draw_w(ax, s, xoff, yoff)


def render(input_path: str, output_path: str, dpi: int = 100):
    with open(input_path, encoding="utf-8") as f:
        d = json.load(f)
    canvas_str = d["schematics"][0]["dataStr"]["canvas"]
    # CA~1000~1000~...~2000~1200
    c = canvas_str.split("~")
    cw, ch = float(c[7]), float(c[8])

    fig, ax = plt.subplots(figsize=(cw / dpi, ch / dpi), dpi=dpi)
    ax.set_xlim(0, cw)
    ax.set_ylim(ch, 0)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    for s in d["schematics"][0]["dataStr"]["shape"]:
        if s.startswith("LIB~"):
            parts = s.split("#@$")
            header = parts[0].split("~")
            try:
                x = float(header[1])
                y = float(header[2])
            except Exception:
                x, y = 0, 0
            for child in parts[1:]:
                draw_shape(ax, child, x, y)
        else:
            draw_shape(ax, s)

    plt.savefig(output_path, dpi=dpi, facecolor="white", bbox_inches="tight", pad_inches=0)
    plt.close()
    print(f"Saved {output_path}")


if __name__ == "__main__":
    here = Path(__file__).parent
    render(here / "semen_sensor_3ch.json", here / "schematic_preview.png")
