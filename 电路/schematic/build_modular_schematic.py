#!/usr/bin/env python3
"""Build a wider, functionally grouped EasyEDA Standard schematic copy."""

from pathlib import Path

import build_lceda_schematic as base

# Keep the original electrical mapping and LCSC-backed component definitions,
# but place the functional blocks with enough space for labels and local wiring.
base.COMPONENTS[:] = [
    {"ref": "J1", "lcsc": "C56816", "value": "SENSOR_6P", "x": 250, "y": 450, "rot": 0},
    {"ref": "U3", "lcsc": "C21379", "value": "CD4051", "x": 700, "y": 450, "rot": 0},
    {"ref": "U2", "lcsc": "C2651584", "value": "LMP91000", "x": 1150, "y": 450, "rot": 0},
    {"ref": "U6", "lcsc": "C403698", "value": "ADR4525", "x": 1150, "y": 700, "rot": 0},
    {"ref": "U1", "lcsc": "C8734", "value": "STM32F103C8T6", "x": 1800, "y": 450, "rot": 0},
    {"ref": "U5", "lcsc": "C14267", "value": "CH340G", "x": 1650, "y": 1100, "rot": 0},
    {"ref": "J2", "lcsc": "C393940", "value": "MICRO_USB", "x": 2150, "y": 1100, "rot": 180},
    {"ref": "U4", "lcsc": "C6186", "value": "AMS1117-3.3", "x": 1300, "y": 1100, "rot": 90},
    {"ref": "X1", "lcsc": "C57131", "value": "8MHz", "x": 1800, "y": 750, "rot": 0},
    {"ref": "X2", "lcsc": "C16369", "value": "12MHz", "x": 1650, "y": 1350, "rot": 0},
]

base.PASSIVES[:] = [
    {"ref": "C1", "lcsc": "C14663", "value": "100nF", "x": 2100, "y": 250, "rot": 90},
    {"ref": "C2", "lcsc": "C14663", "value": "100nF", "x": 2100, "y": 700, "rot": 90},
    {"ref": "C3", "lcsc": "C14663", "value": "100nF", "x": 1000, "y": 250, "rot": 90},
    {"ref": "C4", "lcsc": "C14663", "value": "100nF", "x": 1000, "y": 700, "rot": 90},
    {"ref": "C5", "lcsc": "C1691", "value": "10uF", "x": 1400, "y": 1000, "rot": 90},
    {"ref": "C6", "lcsc": "C1691", "value": "10uF", "x": 1400, "y": 1250, "rot": 90},
    {"ref": "C7", "lcsc": "C1647", "value": "18pF", "x": 1700, "y": 850, "rot": 0},
    {"ref": "C8", "lcsc": "C1647", "value": "18pF", "x": 1900, "y": 850, "rot": 0},
    {"ref": "C9", "lcsc": "C1653", "value": "22pF", "x": 1550, "y": 1450, "rot": 0},
    {"ref": "C10", "lcsc": "C1653", "value": "22pF", "x": 1750, "y": 1450, "rot": 0},
    {"ref": "R1", "lcsc": "C21190", "value": "10k", "x": 1250, "y": 800, "rot": 90},
    {"ref": "R2", "lcsc": "C21190", "value": "10k", "x": 1320, "y": 800, "rot": 90},
    {"ref": "R5", "lcsc": "C21190", "value": "10k", "x": 2200, "y": 600, "rot": 90},
    # LMP91000 external filter cap between C1/C2 pins (10 nF)
    {"ref": "C11", "lcsc": "C1589", "value": "10nF", "x": 1240, "y": 470, "rot": 0},
    # LMP91000 VOUT stabilisation capacitor (10 nF to AGND)
    {"ref": "C12", "lcsc": "C1589", "value": "10nF", "x": 1240, "y": 520, "rot": 0},
    # ADR4525 VREF output bypass (100 nF to GND)
    {"ref": "C13", "lcsc": "C14663", "value": "100nF", "x": 1230, "y": 705, "rot": 0},
]

base.MODULES[:] = [
    {"name": "Sensor Interface", "x": 100, "y": 250, "w": 350, "h": 450},
    {"name": "Analog MUX", "x": 525, "y": 250, "w": 350, "h": 450},
    {"name": "Potentiostat / TIA", "x": 950, "y": 200, "w": 500, "h": 650},
    {"name": "MCU", "x": 1500, "y": 200, "w": 700, "h": 700},
    {"name": "Power & USB-UART", "x": 1100, "y": 950, "w": 1250, "h": 600},
]

# Boundary labels are kept, but moved away from the component bodies.
base.build_schematic(Path(__file__).with_name("semen_sensor_3ch_modular.json"))
Path(__file__).with_name("semen_sensor_3ch_modular_pro_import.json").write_text(
    Path(__file__).with_name("semen_sensor_3ch_modular.json").read_text(), encoding="utf-8"
)
