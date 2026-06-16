#!/usr/bin/env python3
"""Generate AthletIQ PWA icons (blue lightning bolt on dark ground) as PNGs.

Pure stdlib: builds raw RGBA pixels and encodes a PNG with zlib.
No external dependencies required.
"""
import struct
import zlib

# Palette
BG = (15, 23, 42)        # #0F172A dark slate
ACCENT = (59, 130, 246)  # #3B82F6 electric blue
ACCENT_HI = (96, 165, 250)


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def point_in_poly(x, y, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def make_icon(size):
    # Lightning bolt polygon defined in a 0..1 coordinate space, then scaled.
    bolt = [
        (0.56, 0.08),
        (0.30, 0.54),
        (0.46, 0.54),
        (0.40, 0.92),
        (0.72, 0.42),
        (0.54, 0.42),
        (0.66, 0.08),
    ]
    bolt = [(px * size, py * size) for px, py in bolt]

    cx, cy = size / 2.0, size / 2.0
    maxr = size * 0.62
    radius = size * 0.22  # rounded corners of the background tile

    rows = bytearray()
    for y in range(size):
        rows.append(0)  # filter byte (None) per scanline
        for x in range(size):
            # Rounded-rect mask for the background tile
            dx = max(abs(x - cx) - (cx - radius), 0)
            dy = max(abs(y - cy) - (cy - radius), 0)
            if dx * dx + dy * dy > radius * radius:
                rows.extend((0, 0, 0, 0))  # transparent outside the tile
                continue

            # Subtle radial gradient background
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            t = min(d / maxr, 1.0)
            bg = lerp((30, 41, 59), BG, t)

            if point_in_poly(x + 0.5, y + 0.5, bolt):
                # vertical gradient on the bolt for a bit of life
                ty = y / size
                col = lerp(ACCENT_HI, ACCENT, min(max(ty, 0), 1))
                rows.extend((col[0], col[1], col[2], 255))
            else:
                rows.extend((bg[0], bg[1], bg[2], 255))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        c += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return c

    sig = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)  # 8-bit RGBA
    idat = zlib.compress(bytes(rows), 9)
    return sig + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


for s in (192, 512):
    with open(f"icon-{s}.png", "wb") as f:
        f.write(make_icon(s))
    print(f"wrote icon-{s}.png")
