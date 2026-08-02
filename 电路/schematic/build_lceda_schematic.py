#!/usr/bin/env python3
"""Generate a JLCEDA/EasyEDA Standard schematic JSON for a 3-channel
semen electrochemical readout using real LCSC components.

This script fetches symbol shapes from EasyEDA's public API, places and
rotates them, and emits a `.json` project file that can be opened in
JLCEDA 标准版 (JLCEDA Standard).
"""

from __future__ import annotations

import json
import math
import re
import uuid as uuidlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from easyeda_api import fetch_easyeda_component

# ---------------------------------------------------------------------------
# Component database (LCSC code, reference prefix, value, placement)
# ---------------------------------------------------------------------------

COMPONENTS = [
    # Sensor interface
    {"ref": "J1", "lcsc": "C56816", "value": "SENSOR_6P", "x": 200, "y": 400, "rot": 0},
    # Analog mux
    {"ref": "U3", "lcsc": "C21379", "value": "CD4051", "x": 500, "y": 400, "rot": 0},
    # Potentiostat/TIA
    {"ref": "U2", "lcsc": "C2651584", "value": "LMP91000", "x": 850, "y": 400, "rot": 0},
    # Voltage reference
    {"ref": "U6", "lcsc": "C403698", "value": "ADR4525", "x": 850, "y": 680, "rot": 0},
    # MCU
    {"ref": "U1", "lcsc": "C8734", "value": "STM32F103C8T6", "x": 1450, "y": 400, "rot": 0},
    # USB-UART
    {"ref": "U5", "lcsc": "C14267", "value": "CH340G", "x": 1400, "y": 850, "rot": 0},
    # USB connector
    {"ref": "J2", "lcsc": "C393940", "value": "MICRO_USB", "x": 1750, "y": 950, "rot": 90},
    # LDO
    {"ref": "U4", "lcsc": "C6186", "value": "AMS1117-3.3", "x": 1700, "y": 720, "rot": 0},
    # Crystal 8MHz for STM32
    {"ref": "X1", "lcsc": "C57131", "value": "8MHz", "x": 1200, "y": 650, "rot": 0},
    # 12MHz crystal for CH340G
    {"ref": "X2", "lcsc": "C16369", "value": "12MHz", "x": 1200, "y": 950, "rot": 0},
]

PASSIVES = [
    # STM32 decoupling / filter capacitors
    {"ref": "C1", "lcsc": "C14663", "value": "100nF", "x": 1280, "y": 250, "rot": 0},
    {"ref": "C2", "lcsc": "C14663", "value": "100nF", "x": 1620, "y": 250, "rot": 0},
    # LMP91000 and reference bypass
    {"ref": "C3", "lcsc": "C14663", "value": "100nF", "x": 700, "y": 250, "rot": 0},
    {"ref": "C4", "lcsc": "C14663", "value": "100nF", "x": 1000, "y": 250, "rot": 0},
    # Bulk input / output capacitors
    {"ref": "C5", "lcsc": "C1691", "value": "10uF", "x": 1820, "y": 600, "rot": 0},
    {"ref": "C6", "lcsc": "C1691", "value": "10uF", "x": 1850, "y": 800, "rot": 0},
    # Crystal load caps for STM32 8 MHz
    {"ref": "C7", "lcsc": "C1647", "value": "18pF", "x": 1120, "y": 620, "rot": 0},
    {"ref": "C8", "lcsc": "C1647", "value": "18pF", "x": 1120, "y": 720, "rot": 0},
    # Crystal load caps for CH340G 12 MHz
    {"ref": "C9", "lcsc": "C1653", "value": "22pF", "x": 1120, "y": 900, "rot": 0},
    {"ref": "C10", "lcsc": "C1653", "value": "22pF", "x": 1120, "y": 1000, "rot": 0},
    # I2C pullups
    {"ref": "R1", "lcsc": "C21190", "value": "10k", "x": 1050, "y": 520, "rot": 90},
    {"ref": "R2", "lcsc": "C21190", "value": "10k", "x": 1110, "y": 520, "rot": 90},
    # NRST pullup
    {"ref": "R5", "lcsc": "C21190", "value": "10k", "x": 1700, "y": 250, "rot": 0},
    # LMP91000 external filter cap between C1/C2 pins (10 nF)
    {"ref": "C11", "lcsc": "C1589", "value": "10nF", "x": 940, "y": 415, "rot": 0},
    # LMP91000 VOUT stabilisation capacitor (10 nF to AGND)
    {"ref": "C12", "lcsc": "C1589", "value": "10nF", "x": 940, "y": 455, "rot": 0},
    # ADR4525 VREF output bypass (100 nF to GND)
    {"ref": "C13", "lcsc": "C14663", "value": "100nF", "x": 930, "y": 685, "rot": 0},
]

# Pin-to-net mapping for the key nets in this schematic.
# Pin numbers correspond to the LCSC symbols fetched by the script.
CONNECTIONS = {
    "J1": {1: "WE1", 2: "WE2", 3: "WE3", 4: "RE", 5: "CE", 6: "GND"},
    "U3": {
        3: "MUX_OUT",
        6: "GND", 7: "GND", 8: "GND",
        9: "MUX_C", 10: "MUX_B", 11: "MUX_A",
        13: "WE1", 14: "WE2", 15: "WE3",
        16: "3V3",
    },
    "U2": {
        1: "GND", 2: "GND",
        3: "I2C_SCL", 4: "I2C_SDA",
        6: "3V3", 7: "GND",
        8: "VOUT",
        9: "C2_NET", 10: "C1_NET",
        11: "VREF",
        12: "MUX_OUT", 13: "RE", 14: "CE",
        15: "GND",
    },
    "U6": {2: "3V3", 4: "GND", 6: "VREF"},
    "U1": {
        1: "3V3",
        5: "OSC_IN", 6: "OSC_OUT",
        7: "NRST",
        8: "GND", 9: "3V3",
        10: "VOUT",
        18: "MUX_A", 19: "MUX_B", 20: "MUX_C",
        23: "GND", 24: "3V3",
        30: "USART_TX", 31: "USART_RX",
        35: "GND", 36: "3V3",
        42: "I2C_SCL", 43: "I2C_SDA",
        44: "GND",
        47: "GND", 48: "3V3",
    },
    "U5": {
        1: "GND", 4: "3V3", 16: "5V",
        2: "USART_RX", 3: "USART_TX",
        5: "USB_DP", 6: "USB_DM",
        7: "USB_12M_1", 8: "USB_12M_2",
    },
    "J2": {1: "5V", 2: "USB_DM", 3: "USB_DP", 5: "GND"},
    "U4": {1: "GND", 2: "3V3", 3: "5V", 4: "3V3"},
    "X1": {1: "OSC_IN", 3: "OSC_OUT"},
    "X2": {1: "USB_12M_1", 2: "USB_12M_2"},
    "C1": {1: "3V3", 2: "GND"},
    "C2": {1: "3V3", 2: "GND"},
    "C3": {1: "3V3", 2: "GND"},
    "C4": {1: "3V3", 2: "GND"},
    "C5": {1: "3V3", 2: "GND"},
    "C6": {1: "5V", 2: "GND"},
    "C7": {1: "OSC_IN", 2: "GND"},
    "C8": {1: "OSC_OUT", 2: "GND"},
    "C9": {1: "USB_12M_1", 2: "GND"},
    "C10": {1: "USB_12M_2", 2: "GND"},
    "C11": {1: "C1_NET", 2: "C2_NET"},
    "C12": {1: "VOUT", 2: "GND"},
    "C13": {1: "VREF", 2: "GND"},
    "R1": {1: "I2C_SCL", 2: "3V3"},
    "R2": {1: "I2C_SDA", 2: "3V3"},
    "R5": {1: "NRST", 2: "3V3"},
}

MODULES = [
    {"name": "Sensor Interface", "x": 80, "y": 220, "w": 280, "h": 320},
    {"name": "Analog MUX", "x": 380, "y": 220, "w": 260, "h": 320},
    {"name": "Potentiostat / TIA", "x": 680, "y": 220, "w": 320, "h": 320},
    {"name": "Voltage Reference", "x": 680, "y": 560, "w": 320, "h": 180},
    {"name": "MCU", "x": 1080, "y": 220, "w": 540, "h": 360},
    {"name": "Power & USB-UART", "x": 1080, "y": 600, "w": 860, "h": 420},
]


# ---------------------------------------------------------------------------
# Geometry helpers
# ---------------------------------------------------------------------------

def rotate_point(x: float, y: float, angle: int) -> tuple[float, float]:
    """Rotate a point around the origin (clockwise for positive angles in y-down)."""
    if angle == 0:
        return x, y
    if angle == 90:
        return y, -x
    if angle == 180:
        return -x, -y
    if angle == 270:
        return -y, x
    raise ValueError("Only 0/90/180/270 rotations supported")


def transform_points(points: list[tuple[float, float]], angle: int, dx: float, dy: float):
    return [rotate_point(x, y, angle) for x, y in points]


def rotate_rect(x, y, w, h, angle):
    """Return new top-left x,y and width,height after rotating around (0,0)."""
    corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    rotated = [rotate_point(cx, cy, angle) for cx, cy in corners]
    xs = [p[0] for p in rotated]
    ys = [p[1] for p in rotated]
    new_x = min(xs)
    new_y = min(ys)
    if angle in (90, 270):
        new_w = max(ys) - min(ys)
        new_h = max(xs) - min(xs)
    else:
        new_w = max(xs) - min(xs)
        new_h = max(ys) - min(ys)
    return new_x, new_y, new_w, new_h, rotated


def parse_point_list(s: str) -> list[tuple[float, float]]:
    """Parse a space-delimited list of x y pairs."""
    nums = re.findall(r"-?\d+(?:\.\d+)?", s)
    return [(float(nums[i]), float(nums[i + 1])) for i in range(0, len(nums), 2)]


def format_point_list(points: list[tuple[float, float]]) -> str:
    return " ".join(f"{x:.2f} {y:.2f}".rstrip("0").rstrip(".") for x, y in points)


def path_tokenize(d: str) -> list[tuple[str, list[float]]]:
    """Tokenize an SVG-like path into (command, numbers)."""
    d = d.replace(",", " ")
    d = re.sub(r"([MmLlHhVvZz])", r" \1 ", d)
    tokens = d.split()
    tokens = [t for t in tokens if re.match(r"^-?\d+(?:\.\d+)?$|[MmLlHhVvZz]", t)]
    result: list[tuple[str, list[float]]] = []
    i = 0
    cmd = None
    while i < len(tokens):
        tok = tokens[i]
        if tok in "MmLlHhVvZz":
            cmd = tok
            i += 1
            if cmd in "Zz":
                result.append((cmd, []))
            continue
        if cmd is None:
            i += 1
            continue
        if cmd in "MmLl":
            nums = [float(tokens[i]), float(tokens[i + 1])]
            i += 2
        elif cmd in "Hh":
            nums = [float(tokens[i])]
            i += 1
        elif cmd in "Vv":
            nums = [float(tokens[i])]
            i += 1
        else:
            i += 1
            continue
        result.append((cmd, nums))
    return result


def transform_path(d: str, angle: int, dx: float, dy: float) -> str:
    """Transform a small SVG path to absolute M/L segments."""
    tokens = path_tokenize(d)
    start = (0.0, 0.0)
    current = (0.0, 0.0)
    first = None
    points: list[tuple[float, float]] = []
    for cmd, nums in tokens:
        if cmd == "M" or cmd == "L":
            current = (nums[0], nums[1])
            if first is None:
                first = current
                start = current
            points.append(current)
        elif cmd == "H":
            current = (nums[0], current[1])
            points.append(current)
        elif cmd == "V":
            current = (current[0], nums[0])
            points.append(current)
        elif cmd == "m" or cmd == "l":
            current = (current[0] + nums[0], current[1] + nums[1])
            if first is None:
                first = current
                start = current
            points.append(current)
        elif cmd == "h":
            current = (current[0] + nums[0], current[1])
            points.append(current)
        elif cmd == "v":
            current = (current[0], current[1] + nums[0])
            points.append(current)
        elif cmd in "Zz":
            if first is not None:
                current = first
                points.append(current)
    if not points:
        return ""
    transformed = []
    for x, y in points:
        rx, ry = rotate_point(x, y, angle)
        transformed.append((rx + dx, ry + dy))
    # Remove consecutive duplicates
    clean = [transformed[0]]
    for p in transformed[1:]:
        if math.hypot(p[0] - clean[-1][0], p[1] - clean[-1][1]) > 0.01:
            clean.append(p)
    out = f"M {clean[0][0]:.2f} {clean[0][1]:.2f}".rstrip("0").rstrip(".")
    for p in clean[1:]:
        out += f" L {p[0]:.2f} {p[1]:.2f}".rstrip("0").rstrip(".")
    return out


# ---------------------------------------------------------------------------
# Symbol transformation
# ---------------------------------------------------------------------------

def bbox_of_shapes(shapes: list[str]) -> tuple[float, float, float, float]:
    """Compute bounding box of symbol shapes from known primitives."""
    xs: list[float] = []
    ys: list[float] = []
    for s in shapes:
        if not s:
            continue
        parts = s.split("~")
        cmd = parts[0]
        try:
            if cmd == "PL":
                pts = parse_point_list(parts[1])
                xs += [p[0] for p in pts]
                ys += [p[1] for p in pts]
            elif cmd == "R":
                x, y = float(parts[1]), float(parts[2])
                w, h = float(parts[5]), float(parts[6])
                xs += [x, x + w]
                ys += [y, y + h]
            elif cmd == "E":
                cx, cy = float(parts[1]), float(parts[2])
                rx, ry = float(parts[3]), float(parts[4])
                xs += [cx - rx, cx + rx]
                ys += [cy - ry, cy + ry]
            elif cmd == "P":
                header = parts
                if len(header) >= 6:
                    xs.append(float(header[4]))
                    ys.append(float(header[5]))
        except (ValueError, IndexError):
            pass
    if not xs:
        return 0, 0, 0, 0
    return min(xs), min(ys), max(xs), max(ys)


def new_gge(counter: int) -> str:
    return f"gge{counter}"


def renumber_shape(shape: str, id_map: dict[str, str]) -> str:
    """Replace gge/rep ids in a shape string."""
    def repl(m: re.Match) -> str:
        old = m.group(1)
        return id_map.get(old, old)
    # ggeX or repX ids appear as ~id~ or ~id^^ or after M/L etc.
    return re.sub(r"\b(gge[a-zA-Z0-9]+|rep[a-zA-Z0-9]+)\b", repl, shape)


def shape_ids(shape: str) -> list[str]:
    return re.findall(r"\b(gge[a-zA-Z0-9]+|rep[a-zA-Z0-9]+)\b", shape)


def transform_shape(shape: str, angle: int, dx: float, dy: float, id_map: dict[str, str], ref: str, value: str) -> str:
    """Transform one symbol shape string to its placed coordinates."""
    shape = renumber_shape(shape, id_map)
    parts = shape.split("~")
    cmd = parts[0]
    if cmd == "PL":
        # PL~x1 y1 x2 y2 ...~color~width~style~fill~id~locked
        pts = parse_point_list(parts[1])
        new_pts = []
        for x, y in pts:
            rx, ry = rotate_point(x, y, angle)
            new_pts.append((rx + dx, ry + dy))
        parts[1] = format_point_list(new_pts)
        return "~".join(parts)
    if cmd == "R":
        # R~x~y~rx~ry~w~h~...
        x, y = float(parts[1]), float(parts[2])
        rx, ry = parts[3], parts[4]
        w, h = float(parts[5]), float(parts[6])
        nx, ny, nw, nh, _ = rotate_rect(x, y, w, h, angle)
        parts[1] = f"{nx:.2f}".rstrip("0").rstrip(".")
        parts[2] = f"{ny:.2f}".rstrip("0").rstrip(".")
        if rx or ry:
            if angle in (90, 270):
                parts[3], parts[4] = ry, rx
        else:
            parts[3] = parts[4] = ""
        parts[5] = f"{nw:.2f}".rstrip("0").rstrip(".")
        parts[6] = f"{nh:.2f}".rstrip("0").rstrip(".")
        return "~".join(parts)
    if cmd == "E":
        # E~cx~cy~rx~ry~stroke~width~style~fill~id~locked
        cx, cy = float(parts[1]), float(parts[2])
        rx, ry = float(parts[3]), float(parts[4])
        rcx, rcy = rotate_point(cx, cy, angle)
        if angle in (90, 270):
            rx, ry = ry, rx
        parts[1] = f"{rcx + dx:.2f}".rstrip("0").rstrip(".")
        parts[2] = f"{rcy + dy:.2f}".rstrip("0").rstrip(".")
        parts[3] = f"{rx:.2f}".rstrip("0").rstrip(".")
        parts[4] = f"{ry:.2f}".rstrip("0").rstrip(".")
        return "~".join(parts)
    if cmd == "P":
        return transform_pin(shape, angle, dx, dy, ref)
    return shape


def transform_pin(shape: str, angle: int, dx: float, dy: float, ref: str) -> str:
    """Transform a P (pin) shape string."""
    segs = shape.split("^^")
    # Header: P~show~elec~pinNum~x~y~rot~id~?
    header = segs[0].split("~")
    px, py = float(header[4]), float(header[5])
    pr = float(header[6]) if header[6] else 0.0
    npx, npy = rotate_point(px, py, angle)
    npx += dx
    npy += dy
    header[4] = f"{npx:.2f}".rstrip("0").rstrip(".")
    header[5] = f"{npy:.2f}".rstrip("0").rstrip(".")
    header[6] = f"{int((pr + angle) % 360)}"
    segs[0] = "~".join(header)

    # Subpart 1: pin dot coordinate
    if len(segs) > 1:
        coords = segs[1].split("~")
        if len(coords) >= 2:
            dpx, dpy = float(coords[0]), float(coords[1])
            rdx, rdy = rotate_point(dpx, dpy, angle)
            coords[0] = f"{rdx + dx:.2f}".rstrip("0").rstrip(".")
            coords[1] = f"{rdy + dy:.2f}".rstrip("0").rstrip(".")
            segs[1] = "~".join(coords)

    # Subpart 2: path string (may have trailing ~color)
    if len(segs) > 2:
        segs[2] = transform_subpart_path(segs[2], angle, dx, dy)

    # Subpart 3+: text, number, dot, arrow path etc.
    for i in range(3, len(segs)):
        sub = segs[i]
        if not sub:
            continue
        # Detect if sub looks like a path (starts with M or m)
        if sub.strip().upper().startswith("M"):
            segs[i] = transform_subpart_path(sub, angle, dx, dy)
        else:
            fields = sub.split("~")
            # text subparts have at least 5 fields: visible~x~y~angle~text~...
            if len(fields) >= 5:
                try:
                    fx, fy = float(fields[1]), float(fields[2])
                    fa = float(fields[3])
                    frx, fry = rotate_point(fx, fy, angle)
                    fields[1] = f"{frx + dx:.2f}".rstrip("0").rstrip(".")
                    fields[2] = f"{fry + dy:.2f}".rstrip("0").rstrip(".")
                    fields[3] = f"{int((fa + angle) % 360)}"
                    segs[i] = "~".join(fields)
                except ValueError:
                    pass
            elif len(fields) == 3:
                # small dot: visible~x~y
                try:
                    fx, fy = float(fields[1]), float(fields[2])
                    frx, fry = rotate_point(fx, fy, angle)
                    fields[1] = f"{frx + dx:.2f}".rstrip("0").rstrip(".")
                    fields[2] = f"{fry + dy:.2f}".rstrip("0").rstrip(".")
                    segs[i] = "~".join(fields)
                except ValueError:
                    pass
            elif len(fields) == 2 and fields[1].strip().upper().startswith("M"):
                # arrow/path with leading visibility: visible~M...
                segs[i] = fields[0] + "~" + transform_subpart_path(fields[1], angle, dx, dy)

    return "^^".join(segs)


def transform_subpart_path(sub: str, angle: int, dx: float, dy: float) -> str:
    """A P subpart may be 'M...~#color' -- keep color after transformation."""
    parts = sub.split("~", 1)
    path = transform_path(parts[0], angle, dx, dy)
    if len(parts) > 1:
        return f"{path}~{parts[1]}"
    return path


def transform_symbol(shapes: list[str], ref: str, value: str, angle: int, target_x: float, target_y: float, gge_counter: int) -> tuple[list[str], dict[int, tuple[float, float, int]], int]:
    """Place a symbol at target_x, target_y with rotation.
    Returns (transformed child shape strings, pin positions/rotations by pin number, next gge counter).
    """
    minx, miny, maxx, maxy = bbox_of_shapes(shapes)
    cx = (minx + maxx) / 2.0
    cy = (miny + maxy) / 2.0
    dx = target_x - cx
    dy = target_y - cy

    # Build id map
    ids = set()
    for s in shapes:
        ids.update(shape_ids(s))
    id_map = {old: new_gge(gge_counter + i) for i, old in enumerate(sorted(ids))}
    gge_counter += len(ids)

    out: list[str] = []
    pins: dict[int, tuple[float, float, int]] = {}
    for s in shapes:
        new_s = transform_shape(s, angle, dx, dy, id_map, ref, value)
        out.append(new_s)
        # Extract pin positions and rotations from P shapes
        if s.startswith("P~"):
            header = s.split("^^")[0].split("~")
            try:
                pin_num = int(header[3])
            except (ValueError, IndexError):
                pin_num = 0
            if pin_num:
                px, py = float(header[4]), float(header[5])
                pr = float(header[6]) if header[6] else 0.0
                npx, npy = rotate_point(px, py, angle)
                pins[pin_num] = (npx + dx, npy + dy, int((pr + angle) % 360))
    return out, pins, gge_counter


# ---------------------------------------------------------------------------
# Schematic assembly
# ---------------------------------------------------------------------------

def make_lib_header(ref: str, value: str, lcsc: str, x: float, y: float, rotation: int,
                    symbol_uuid: str, footprint_uuid: str, symbol_data: dict, gge: str, timestamp: int) -> str:
    c_para = symbol_data.get("c_para", {})
    prefix = symbol_data.get("pre", "U?").rstrip("?")
    if not prefix:
        prefix = "U"
    name = symbol_data.get("name", value)
    package = symbol_data.get("package", "")
    mfr = symbol_data.get("Manufacturer", "")
    mpn = symbol_data.get("Manufacturer Part", "")
    # Heuristic for spiceSymbolName: use package for passives/connectors, else part name
    if prefix in ("R", "C", "L", "D", "J"):
        spice_symbol = package or name
    else:
        spice_symbol = name
    params = (
        f"package`{package}`"
        f"BOM_Manufacturer`{mfr}`"
        f"BOM_Manufacturer Part`{mpn}`"
        f"BOM_Supplier Part`{lcsc}`"
        f"BOM_Supplier`LCSC`"
        f"link`{symbol_data.get('datasheet_url', '')}`"
        f"Contributor`science_project`"
        f"spicePre`{prefix}`"
        f"spiceSymbolName`{spice_symbol}`"
    )
    # Binding ID is a 16-char hex in template examples
    bind = str(uuidlib.uuid4()).replace("-", "")[:16]
    return f"LIB~{x}~{y}~{params}~{rotation}~0~{gge}~{symbol_uuid}~{footprint_uuid}~1~{bind}~yes~yes~~{timestamp}~"


def make_text_shape(mark: str, x: float, y: float, text: str, gge: str, visible: int = 1) -> str:
    return f"T~{mark}~{x}~{y}~0~#000080~Arial~9pt~~~~comment~{text}~{visible}~start~{gge}~1~pinpart"


def make_netlabel(x: float, y: float, name: str, gge: str, color: str = "#0000FF") -> str:
    return f"N~{x}~{y}~0~{color}~{name}~{gge}~start~{x + 2}~{y - 2.5}~Times New Roman~7pt~1"


def make_wire(x1: float, y1: float, x2: float, y2: float, gge: str, color: str = "#008800") -> str:
    return f"W~{x1} {y1} {x2} {y2}~{color}~1~0~none~{gge}~1"


def make_module_box(x: float, y: float, w: float, h: float, name: str, gge_text: str, gge_rect: str) -> list[str]:
    rect = f"R~{x}~{y}~~~{w}~{h}~#000000~1~1~none~{gge_rect}~0"
    text = f"T~L~{x + 5}~{y + 15}~0~#000000~~9pt~~~~comment~{name}~1~start~{gge_text}~0~pinpart"
    return [rect, text]


def build_schematic(output_path: str | Path) -> None:
    output_path = Path(output_path)
    gge_counter = 1000
    shape_list: list[str] = []
    # Place frame and title info (copy from template or generate a simple border)
    # For now, omit frame and use module boxes only.

    # Fetch component data and place components
    placed: dict[str, Any] = {}
    for comp in COMPONENTS + PASSIVES:
        lcsc = comp["lcsc"]
        data = fetch_easyeda_component(lcsc)
        if not data:
            print(f"Warning: no data for {lcsc}")
            continue
        # Get symbol and footprint uuids from svgs
        import urllib.request, gzip, json as _json
        headers = {"User-Agent": "circuit-weaver/0.6 (KiCad automation)", "Accept-Encoding": "gzip"}
        req = urllib.request.Request(f"https://easyeda.com/api/products/{lcsc}/svgs", headers=headers)
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read()
            if resp.headers.get("Content-Encoding") == "gzip":
                raw = gzip.decompress(raw)
        svgs = _json.loads(raw.decode("utf-8"))["result"]
        symbol_uuid = svgs[0]["component_uuid"]
        footprint_uuid = svgs[-1]["component_uuid"]
        # Fetch symbol JSON to get c_para and dataStr head
        req = urllib.request.Request(f"https://easyeda.com/api/components/{symbol_uuid}", headers=headers)
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read()
            if resp.headers.get("Content-Encoding") == "gzip":
                raw = gzip.decompress(raw)
        sym_json = _json.loads(raw.decode("utf-8"))["result"]
        c_para = sym_json.get("dataStr", {}).get("head", {}).get("c_para", {})
        symbol_data = {
            "pre": c_para.get("pre", data.get("prefix", "U?")),
            "name": c_para.get("name", data["title"]),
            "package": c_para.get("package", data["package"]),
            "Manufacturer": c_para.get("Manufacturer", ""),
            "Manufacturer Part": c_para.get("Manufacturer Part", ""),
            "datasheet_url": c_para.get("link", data.get("datasheet_url", "")),
        }

        child_shapes, pins, gge_counter = transform_symbol(
            data["symbol_shapes"][0],
            comp["ref"],
            comp["value"],
            comp.get("rot", 0),
            comp["x"],
            comp["y"],
            gge_counter,
        )
        gge_inst = new_gge(gge_counter)
        gge_counter += 1
        header = make_lib_header(
            comp["ref"], comp["value"], lcsc, comp["x"], comp["y"], comp.get("rot", 0),
            symbol_uuid, footprint_uuid, symbol_data, gge_inst, 0,
        )
        # Add component text labels above bounding box
        minx, miny, maxx, maxy = bbox_of_shapes(data["symbol_shapes"][0])
        # Approximate text positions (target center + top offsets)
        tx = comp["x"]
        ty = comp["y"] - (maxy - miny) / 2 - 25
        text_name = make_text_shape("N", tx, ty, comp["value"], new_gge(gge_counter))
        gge_counter += 1
        text_pref = make_text_shape("P", tx - 15, ty - 15, comp["ref"], new_gge(gge_counter))
        gge_counter += 1
        lib_string = header + "#@$" + text_pref + "#@$" + text_name + "#@$" + "#@$".join(child_shapes)
        shape_list.append(lib_string)
        placed[comp["ref"]] = {
            "comp": comp,
            "pins": pins,
            "bbox": (minx, miny, maxx, maxy),
        }

    # Group pins by net for each component and route a single netlabel per net.
    # This drastically reduces label clutter while preserving logical connectivity.
    dir_map = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}
    for ref, pin_map in CONNECTIONS.items():
        comp_data = placed.get(ref)
        if not comp_data:
            continue
        pins = comp_data["pins"]
        # Group by net
        net_groups: dict[str, list[tuple[float, float, int]]] = {}
        for pin_num, net_name in pin_map.items():
            if pin_num not in pins:
                continue
            net_groups.setdefault(net_name, []).append(pins[pin_num])

        for net_name, pin_infos in net_groups.items():
            avg_x = sum(p[0] for p in pin_infos) / len(pin_infos)
            avg_y = sum(p[1] for p in pin_infos) / len(pin_infos)
            avg_dx = sum(dir_map.get(p[2], (1, 0))[0] for p in pin_infos)
            avg_dy = sum(dir_map.get(p[2], (1, 0))[1] for p in pin_infos)
            norm = math.hypot(avg_dx, avg_dy)
            if norm < 0.1:
                # Default rightward if no clear direction
                ux, uy = 1.0, 0.0
            else:
                ux, uy = avg_dx / norm, avg_dy / norm
            # Junction point slightly outside the component
            jx = avg_x + ux * 25
            jy = avg_y + uy * 25
            # Draw a wire from each pin to the junction
            for px, py, _ in pin_infos:
                shape_list.append(make_wire(px, py, jx, jy, new_gge(gge_counter), color="#008800"))
                gge_counter += 1
            # Place one netlabel at the junction
            shape_list.append(make_netlabel(jx, jy, net_name, new_gge(gge_counter)))
            gge_counter += 1

    # Module dashed boxes
    for mod in MODULES:
        rect_gge = new_gge(gge_counter)
        gge_counter += 1
        text_gge = new_gge(gge_counter)
        gge_counter += 1
        shape_list.extend(make_module_box(mod["x"], mod["y"], mod["w"], mod["h"], mod["name"], text_gge, rect_gge))

    # Strategic netlabels for cross-module readability (placed in empty spaces)
    extra_nets = {
        "WE1": (260, 280),
        "WE2": (260, 300),
        "WE3": (260, 320),
        "RE": (260, 340),
        "CE": (260, 360),
        "MUX_OUT": (620, 280),
        "VOUT": (980, 280),
        "I2C_SCL": (1180, 380),
        "I2C_SDA": (1180, 400),
        "USART_TX": (1380, 680),
        "USART_RX": (1380, 700),
        "VREF": (880, 480),
    }
    for name, (nx, ny) in extra_nets.items():
        shape_list.append(make_netlabel(nx, ny, name, new_gge(gge_counter)))
        gge_counter += 1

    # Global title / notes
    shape_list.append(make_text_shape("L", 100, 100, "3-channel semen electrochemical sensor readout", new_gge(gge_counter)))
    gge_counter += 1
    shape_list.append(make_text_shape("L", 100, 130, "Generic 3-channel: Fructose / Glucose / Zn-ion (replace enzyme per analyte)", new_gge(gge_counter)))
    gge_counter += 1

    # Build project JSON
    sch = {
        "editorVersion": "6.4.25",
        "docType": "5",
        "title": "semen_sensor_3ch",
        "description": "3-channel electrochemical readout for semen indicators",
        "schematics": [
            {
                "docType": "1",
                "title": "Sheet 1",
                "description": "",
                "dataStr": {
                    "head": {
                        "docType": "1",
                        "editorVersion": "6.4.25",
                        "newgId": True,
                        "c_para": {"Prefix Start": "1"},
                        "c_spiceCmd": "null",
                        "hasIdFlag": True,
                        "uuid": str(uuidlib.uuid4()).replace("-", ""),
                        "x": "0",
                        "y": "0",
                        "portOfADImportHack": "",
                        "importFlag": 0,
                        "transformList": "",
                    },
                    "canvas": "CA~1000~1000~#FFFFFF~yes~#CCCCCC~10~2000~1200~line~10~pixel~5~0~0",
                    "shape": shape_list,
                },
            }
        ],
    }
    output_path.write_text(json.dumps(sch, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    build_schematic(Path(__file__).with_name("semen_sensor_3ch.json"))
    # Pro-edition import uses the same Standard-format file
    Path(__file__).with_name("semen_sensor_3ch_pro_import.json").write_text(
        Path(__file__).with_name("semen_sensor_3ch.json").read_text(), encoding="utf-8"
    )
