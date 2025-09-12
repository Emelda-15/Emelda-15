#!/usr/bin/env python3
"""
Export the poster SVG to a PNG image using CairoSVG.

Usage:
  python3 export_png.py [--width 1414] [--height 2000] [--out friday_vespers_poster.png]
"""

from __future__ import annotations

import argparse
import pathlib
import sys

try:
    import cairosvg  # type: ignore
except Exception as exc:  # pragma: no cover - import helper
    sys.stderr.write(
        "CairoSVG is required. Install with: pip install cairosvg\n"
    )
    raise


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Export SVG to PNG")
    parser.add_argument(
        "--svg",
        default=str(pathlib.Path(__file__).with_name("friday_vespers_poster.svg")),
        help="Path to the SVG input file",
    )
    parser.add_argument(
        "--out",
        default=str(pathlib.Path(__file__).with_name("friday_vespers_poster.png")),
        help="Output PNG path",
    )
    parser.add_argument("--width", type=int, default=1414, help="PNG width in pixels")
    parser.add_argument("--height", type=int, default=2000, help="PNG height in pixels")
    return parser.parse_args()


def export(svg_path: str, out_path: str, width: int, height: int) -> None:
    svg_abs = str(pathlib.Path(svg_path).resolve())
    out_abs = str(pathlib.Path(out_path).resolve())
    cairosvg.svg2png(url=svg_abs, write_to=out_abs, output_width=width, output_height=height)


def main() -> None:
    args = parse_args()
    export(args.svg, args.out, args.width, args.height)
    print(f"Exported PNG -> {args.out}")


if __name__ == "__main__":
    main()

