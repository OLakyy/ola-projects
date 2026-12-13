#!/usr/bin/env python3
"""Generate a dimensioned parking-lot layout as SVG.

Default: 200 spaces, 2.5m x 5.0m, 10 rows x 20, 6.0m aisles,
50m x 74m site. Dependency-free (standard library only).
"""
import argparse

SPACE_W, SPACE_D, AISLE = 2.5, 5.0, 6.0  # metres


def layout(rows: int, cols: int):
    """Yield (number, x, y) for each space, rows paired around aisles."""
    n = 0
    y = 0.0
    for r in range(rows):
        for c in range(cols):
            n += 1
            yield n, c * SPACE_W, y
        y += SPACE_D
        if r % 2 == 1 and r != rows - 1:
            y += AISLE
    return


def site_size(rows: int, cols: int):
    width = cols * SPACE_W
    depth = rows * SPACE_D + max(0, (rows // 2 - 1)) * AISLE if rows > 2 else rows * SPACE_D
    return width, depth


def render(rows: int, cols: int) -> str:
    width, depth = site_size(rows, cols)
    scale = 12  # px per metre
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width*scale:.0f}" height="{depth*scale:.0f}" '
        f'viewBox="0 0 {width} {depth}">',
        f'<rect x="0" y="0" width="{width}" height="{depth}" '
        f'fill="#f4f4f5" stroke="#111" stroke-width="0.15"/>',
    ]
    for n, x, y in layout(rows, cols):
        parts.append(
            f'<rect x="{x}" y="{y}" width="{SPACE_W}" height="{SPACE_D}" '
            f'fill="white" stroke="#555" stroke-width="0.05"/>'
            f'<text x="{x+SPACE_W/2}" y="{y+SPACE_D/2}" font-size="0.9" '
            f'text-anchor="middle" dominant-baseline="middle">{n}</text>'
        )
    parts.append("</svg>")
    return "\n".join(parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rows", type=int, default=10)
    ap.add_argument("--cols", type=int, default=20)
    ap.add_argument("--out", default="parking.svg")
    args = ap.parse_args()
    svg = render(args.rows, args.cols)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(svg)
    w, d = site_size(args.rows, args.cols)
    print(f"{args.rows*args.cols} spaces, site {w:.1f}m x {d:.1f}m -> {args.out}")


if __name__ == "__main__":
    main()
