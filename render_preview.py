#!/usr/bin/env python3
"""Render a simple SVG preview of a JLCEDA/EasyEDA Standard schematic JSON."""

from __future__ import annotations

import json
import re
from pathlib import Path


def parse_point_list(s: str):
    nums = re.findall(r"-?\d+(?:\.\d+)?", s)
    return [(float(nums[i]), float(nums[i + 1])) for i in range(0, len(nums), 2)]


def extract_text(parts: list[str]) -> str:
    try:
        idx = parts.index("comment")
        return parts[idx + 1]
    except (ValueError, IndexError):
        return ""


def shape_to_svg(shape: str, xs: list[float], ys: list[float]):
    """Append SVG primitives for one EasyEDA shape string; update xs/ys."""
    if not shape:
        return ""
    parts = shape.split("~")
    cmd = parts[0]
    out = []

    def add_point(x, y):
        xs.append(x)
        ys.append(y)

    try:
        if cmd == "W":
            pts = parse_point_list(parts[1])
            if len(pts) >= 2:
                d = "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts)
                out.append(f'<path d="{d}" fill="none" stroke="blue" stroke-width="1"/>')
                for x, y in pts:
                    add_point(x, y)
        elif cmd == "PL":
            pts = parse_point_list(parts[1])
            if len(pts) >= 2:
                d = "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts)
                color = parts[2] if len(parts) > 2 else "black"
                out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1"/>')
                for x, y in pts:
                    add_point(x, y)
        elif cmd == "R":
            x, y = float(parts[1]), float(parts[2])
            w, h = float(parts[5]), float(parts[6])
            color = parts[7] if len(parts) > 7 else "black"
            out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="none" stroke="{color}" stroke-width="1"/>')
            add_point(x, y); add_point(x + w, y + h)
        elif cmd == "E":
            cx, cy = float(parts[1]), float(parts[2])
            rx, ry = float(parts[3]), float(parts[4])
            color = parts[5] if len(parts) > 5 else "black"
            out.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="none" stroke="{color}" stroke-width="1"/>')
            add_point(cx - rx, cy - ry); add_point(cx + rx, cy + ry)
        elif cmd == "P":
            if len(parts) >= 6:
                px, py = float(parts[4]), float(parts[5])
                out.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="1.5" fill="black"/>')
                add_point(px, py)
        elif cmd == "T":
            x, y = float(parts[2]), float(parts[3])
            txt = extract_text(parts)
            color = parts[5] if len(parts) > 5 else "black"
            if txt:
                out.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-size="10" font-family="Arial">{html_escape(txt)}</text>')
            add_point(x, y)
        elif cmd == "N":
            x, y = float(parts[1]), float(parts[2])
            name = parts[5] if len(parts) > 5 else ""
            out.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="red" font-size="9" font-family="Arial">{html_escape(name)}</text>')
            add_point(x, y)
    except (ValueError, IndexError):
        pass
    return "\n".join(out)


def html_escape(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render(schematic_json: Path, output_svg: Path):
    with open(schematic_json, encoding="utf-8") as f:
        data = json.load(f)

    shapes = data["schematics"][0]["dataStr"]["shape"]
    canvas = data["schematics"][0]["dataStr"].get("canvas", "")
    try:
        c = canvas.split("~")
        origin_x, origin_y = float(c[1]), float(c[2])
        width, height = float(c[7]), float(c[8])
    except Exception:
        origin_x, origin_y, width, height = 1000, 1000, 2000, 1200

    xs: list[float] = []
    ys: list[float] = []
    svg_parts: list[str] = []

    for s in shapes:
        if s.startswith("LIB~"):
            segments = s.split("#@$")
            # header coordinates give placement but children are already absolute;
            # just use the header point for bbox expansion.
            try:
                hp = segments[0].split("~")
                xs.append(float(hp[1]))
                ys.append(float(hp[2]))
            except (ValueError, IndexError):
                pass
            for seg in segments[1:]:
                svg_parts.append(shape_to_svg(seg, xs, ys))
        else:
            svg_parts.append(shape_to_svg(s, xs, ys))

    if xs and ys:
        minx, maxx = min(xs), max(xs)
        miny, maxy = min(ys), max(ys)
    else:
        minx, maxx = origin_x - width / 2, origin_x + width / 2
        miny, maxy = origin_y - height / 2, origin_y + height / 2

    pad = 50
    viewbox = f"{minx - pad} {miny - pad} {maxx - minx + 2*pad} {maxy - miny + 2*pad}"
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" width="100%" height="100%" preserveAspectRatio="xMidYMid meet">
<rect x="{minx - pad}" y="{miny - pad}" width="{maxx - minx + 2*pad}" height="{maxy - miny + 2*pad}" fill="white"/>
{chr(10).join(svg_parts)}
</svg>
'''
    output_svg.write_text(svg, encoding="utf-8")
    print(f"Saved SVG preview to {output_svg}")


if __name__ == "__main__":
    render(Path("semen_sensor_3ch.json"), Path("schematic_preview.svg"))
