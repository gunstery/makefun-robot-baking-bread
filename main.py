# One Image: A Friendly Robot Trying to Bake Bread
# Entry for make.fun bounty u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef
# Draws a tiny, earnest kitchen robot dusted in flour, proudly holding a
# hilariously lopsided sourdough loaf, writes /output/entry.png 1024x1024.
# Pure standard library: pixels computed here, PNG encoded with zlib.
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def blend(x, y, color, alpha):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        for k in range(3):
            px[i + k] = int(px[i + k] * (1 - alpha) + color[k] * alpha)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, color)


def ellipse(cx, cy, rx, ry, color, alpha=1.0):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                if alpha >= 1.0:
                    put(x, y, color)
                else:
                    blend(x, y, color, alpha)


def rrect(x0, y0, x1, y1, r, color):
    for y in range(y0, y1):
        for x in range(x0, x1):
            cx = min(max(x, x0 + r), x1 - r)
            cy = min(max(y, y0 + r), y1 - r)
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r or x0 + r <= x < x1 - r or y0 + r <= y < y1 - r:
                put(x, y, color)


def line(x0, y0, x1, y1, width, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        ellipse(int(x0 + (x1 - x0) * s / steps), int(y0 + (y1 - y0) * s / steps), width, width, color)


def flour_dust(cx, cy, spread, count, seed):
    state = seed
    for _ in range(count):
        state = (state * 1103515245 + 12345) % (2 ** 31)
        dx = (state % (2 * spread)) - spread
        state = (state * 1103515245 + 12345) % (2 ** 31)
        dy = (state % (2 * spread)) - spread
        ellipse(cx + dx, cy + dy, 2 + state % 5, 2 + state % 5, (255, 255, 250), 0.75)


def background():
    for y in range(H):
        t = y / H
        rect(0, y, W, y + 1, (int(252 - 30 * t), int(232 - 42 * t), int(198 - 48 * t)))
    ellipse(210, 190, 300, 220, (255, 246, 214), 0.55)
    rect(90, 300, 934, 322, (176, 124, 78))
    rect(90, 322, 934, 334, (140, 94, 56))
    for jx, jc in [(150, (214, 92, 72)), (250, (240, 190, 90)), (760, (110, 170, 160)), (855, (220, 140, 90))]:
        rrect(jx, 228, jx + 62, 300, 12, jc)
        rect(jx - 4, 214, jx + 66, 232, (120, 82, 52))
    rect(0, 820, W, H, (188, 132, 84))
    rect(0, 820, W, 846, (214, 160, 104))
    for x in range(0, W, 128):
        rect(x, 846, x + 4, H, (160, 110, 66))
    line(512, 0, 512, 92, 5, (90, 70, 54))
    ellipse(512, 128, 92, 44, (84, 120, 140))
    ellipse(512, 150, 70, 26, (255, 226, 150))
    ellipse(512, 190, 210, 90, (255, 238, 190), 0.28)


def robot():
    steel = (168, 196, 208)
    steel_dark = (116, 150, 168)
    cream = (246, 240, 226)
    ellipse(512, 858, 250, 36, (120, 82, 48), 0.35)
    rrect(430, 742, 478, 830, 16, steel_dark)
    rrect(546, 742, 594, 830, 16, steel_dark)
    ellipse(448, 842, 58, 22, (84, 104, 120))
    ellipse(576, 842, 58, 22, (84, 104, 120))
    rrect(372, 520, 652, 762, 70, steel)
    rrect(372, 520, 652, 580, 70, (196, 220, 230))
    rrect(424, 596, 600, 750, 34, cream)
    line(424, 612, 372, 548, 10, cream)
    line(600, 612, 652, 548, 10, cream)
    ellipse(512, 690, 30, 30, (232, 120, 96))
    ellipse(512, 690, 16, 16, (250, 200, 120))
    line(392, 566, 300, 452, 34, steel)
    line(632, 566, 724, 452, 34, steel)
    ellipse(296, 446, 42, 42, steel_dark)
    ellipse(728, 446, 42, 42, steel_dark)
    rrect(392, 300, 632, 528, 64, steel)
    rrect(392, 300, 632, 362, 64, (200, 224, 234))
    ellipse(384, 420, 30, 44, steel_dark)
    ellipse(640, 420, 30, 44, steel_dark)
    line(512, 300, 512, 238, 7, steel_dark)
    ellipse(512, 224, 26, 26, (236, 92, 84))
    ellipse(503, 215, 8, 8, (255, 210, 200))
    ellipse(512, 292, 138, 40, cream)
    ellipse(448, 252, 72, 56, cream)
    ellipse(512, 232, 84, 66, (255, 252, 244))
    ellipse(578, 252, 70, 54, cream)
    rrect(428, 376, 596, 496, 44, (44, 62, 76))
    ellipse(476, 424, 17, 24, (255, 244, 200))
    ellipse(548, 424, 17, 24, (255, 244, 200))
    ellipse(481, 415, 6, 8, (255, 255, 255))
    ellipse(553, 415, 6, 8, (255, 255, 255))
    for a in range(200, 341):
        rad = math.radians(a)
        ellipse(int(512 + 34 * math.cos(rad)), int(452 - 24 * math.sin(rad)), 6, 6, (255, 214, 170))
    ellipse(452, 462, 20, 13, (244, 150, 130), 0.8)
    ellipse(572, 462, 20, 13, (244, 150, 130), 0.8)


def loaf():
    crust = (196, 124, 58)
    crust_light = (226, 162, 92)
    ellipse(452, 300, 178, 96, crust)
    ellipse(618, 330, 118, 68, crust)
    ellipse(700, 362, 62, 40, (178, 108, 48))
    ellipse(430, 272, 150, 70, crust_light)
    ellipse(596, 312, 92, 48, crust_light)
    for sx, sy in [(392, 260), (472, 244), (548, 260)]:
        line(sx - 34, sy + 16, sx + 34, sy - 16, 9, (248, 226, 180))
    flour_dust(470, 262, 120, 90, 12345)
    for sx in (400, 512, 624):
        for t in range(70):
            blend(int(sx + 22 * math.sin(t / 11.0)), 300 - t, (255, 255, 255), 0.35)


def foreground():
    flour_dust(512, 560, 150, 70, 777)
    flour_dust(512, 850, 330, 110, 4242)
    line(120, 886, 300, 886, 20, (216, 172, 116))
    line(96, 886, 128, 886, 10, (160, 112, 66))
    line(292, 886, 324, 886, 10, (160, 112, 66))
    ellipse(838, 892, 92, 34, (110, 160, 176))
    ellipse(838, 878, 92, 26, (246, 240, 226))
    flour_dust(838, 872, 60, 40, 999)


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += px[y * W * 3:(y + 1) * W * 3]

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main():
    background()
    robot()
    loaf()
    foreground()
    os.makedirs("/output", exist_ok=True)
    print("wrote /output/entry.png", write_png("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
