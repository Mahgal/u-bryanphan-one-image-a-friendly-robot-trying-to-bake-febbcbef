"""One Image: A Friendly Robot Trying to Bake Bread.

Gate: /output/entry.png, PNG/JPEG <=1MiB, 1024x1024. Drawn with
stdlib only, deterministic pixels. Composition notes (this
session): one comic idea, readable at thumbnail size — a tiny
round robot, flour-dusted, proudly presenting a lopsided loaf
that leans like it is escaping. Warm kitchen backdrop, big
silhouette, rosy cheeks, one sweat drop of effort, flour paw
prints. Revision: loaf tilted 18 degrees and oversized; the
robot's eyes look up at it, selling pride over perfection.
"""
import os, struct, sys, zlib

W = H = 1024  # gate size, square
px = bytearray(W * H * 3)

def set_px(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)

def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(rgb)

def ellipse(cx, cy, rx, ry, rgb, tilt=0.0):
    import math
    ct, st = math.cos(tilt), math.sin(tilt)
    R = int(max(rx, ry)) + 2
    for y in range(cy - R, cy + R):
        for x in range(cx - R, cx + R):
            dx, dy = x - cx, y - cy
            u = dx * ct + dy * st
            v = -dx * st + dy * ct
            if (u / rx) ** 2 + (v / ry) ** 2 <= 1.0:
                set_px(x, y, rgb)

def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)

def thick_line(x0, y0, x1, y1, r, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        circle(int(x0 + (x1 - x0) * i / steps), int(y0 + (y1 - y0) * i / steps), r, rgb)

CREAM = (252, 240, 214); WALL = (247, 214, 165); FLOOR = (196, 138, 92)
TEAL = (64, 170, 178); TEAL_D = (38, 120, 130); STEEL = (210, 222, 228)
DARK = (42, 48, 58); CRUST = (196, 124, 52); CRUST_D = (160, 92, 36)
CRUMB = (244, 205, 140); FLOUR = (255, 252, 244); PINK = (248, 150, 150)
RED = (214, 84, 76); YELLOW = (250, 200, 80)

def draw():
    rect(0, 0, W, 760, WALL)
    rect(0, 760, W, H, FLOOR)
    for x in range(0, W, 128):            # floor boards
        rect(x, 760, x + 4, H, (176, 118, 76))
    circle(512, 430, 360, CREAM)          # warm halo behind hero
    # window + hanging pans, kept simple and out of the silhouette
    rect(70, 90, 290, 330, (255, 248, 226)); rect(70, 90, 290, 330, WALL)
    rect(82, 102, 278, 318, (190, 226, 238)); rect(172, 102, 188, 318, CREAM)
    rect(82, 200, 278, 214, CREAM); circle(140, 150, 30, YELLOW)
    circle(850, 180, 62, (150, 160, 168)); circle(850, 180, 48, (176, 186, 194))
    rect(842, 100, 858, 126, DARK)
    # table
    rect(180, 800, 844, 836, (150, 96, 58)); rect(220, 836, 252, 980, (128, 80, 48))
    rect(772, 836, 804, 980, (128, 80, 48))
    # robot legs + feet
    rect(452, 700, 492, 790, TEAL_D); rect(532, 700, 572, 790, TEAL_D)
    ellipse(462, 800, 52, 22, RED); ellipse(562, 800, 52, 22, RED)
    # body: round teal belly with cream panel and heart light
    ellipse(512, 610, 165, 150, TEAL)
    ellipse(512, 640, 112, 102, CREAM)
    circle(512, 612, 26, RED); circle(494, 600, 18, RED); circle(530, 600, 18, RED)
    rect(486, 612, 538, 646, RED)
    for i, c in enumerate((RED, YELLOW, TEAL_D)):
        circle(462 + i * 50, 700, 13, c)
    # arms raised, presenting the tray
    thick_line(380, 580, 268, 340, 30, TEAL)
    thick_line(644, 580, 756, 340, 30, TEAL)
    circle(262, 332, 34, STEEL); circle(762, 332, 34, STEEL)
    # head
    ellipse(512, 380, 175, 150, STEEL)
    ellipse(512, 392, 140, 118, (38, 52, 66))       # face screen
    circle(452, 372, 26, (140, 240, 235)); circle(572, 372, 26, (140, 240, 235))
    circle(460, 362, 9, FLOUR); circle(580, 362, 9, FLOUR)   # eyes look up at loaf
    for x in range(472, 553):                        # proud smile arc
        import math
        y = int(428 + 26 * math.sin((x - 472) / 80 * math.pi))
        circle(x, y, 6, (140, 240, 235))
    ellipse(398, 428, 30, 18, PINK); ellipse(626, 428, 30, 18, PINK)
    # antenna with chef-hat puff, flour dusted
    rect(504, 196, 520, 244, TEAL_D); circle(512, 186, 24, YELLOW)
    ellipse(430, 252, 62, 40, FLOUR); ellipse(512, 232, 74, 48, FLOUR)
    ellipse(594, 252, 62, 40, FLOUR); rect(428, 252, 596, 292, FLOUR)
    # ears
    circle(332, 392, 30, TEAL); circle(692, 392, 30, TEAL)
    # tray + lopsided loaf leaning hard to its left
    ellipse(512, 330, 300, 30, (168, 178, 186)); ellipse(512, 323, 300, 27, (196, 206, 214))
    ellipse(500, 238, 225, 96, CRUST, tilt=-0.30)
    ellipse(468, 214, 190, 74, CRUMB, tilt=-0.30)
    ellipse(430, 192, 142, 50, (250, 222, 168), tilt=-0.30)
    for dx, dy in ((-120, -52), (-30, -78), (66, -66)):     # scoring slashes
        thick_line(500 + dx, 238 + dy, 548 + dx, 212 + dy, 9, CRUST_D)
    circle(700, 190, 20, CRUST)                              # escaping dough blob
    circle(736, 152, 13, CRUST)
    # flour dust: on head, arms, table, air
    for x, y, r in ((420, 300, 16), (610, 320, 13), (330, 520, 14), (700, 540, 12),
                    (300, 820, 20), (720, 824, 16), (512, 828, 22), (210, 420, 9),
                    (820, 430, 10), (250, 640, 8), (790, 660, 9)):
        ellipse(x, y, r, r * 2 // 3, FLOUR)
    # sweat drop of effort
    ellipse(716, 420, 16, 24, (120, 200, 240)); circle(716, 396, 8, (120, 200, 240))
    # steam curls over the loaf
    for cx in (400, 512, 624):
        for i in range(46):
            import math
            x = int(cx + 16 * math.sin(i / 7.0)); y = 130 - i * 2
            circle(x, y, 5, (255, 255, 255))

def png_bytes():
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(px[y * W * 3:(y + 1) * W * 3])
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))

def main(argv):
    draw()
    data = png_bytes()
    assert len(data) <= 1048576, len(data)
    if "--selftest" in argv:
        import hashlib
        print(f"selftest ok bytes={len(data)} sha256={hashlib.sha256(data).hexdigest()}")
        return 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.png"), "wb") as fh:
        fh.write(data)
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
