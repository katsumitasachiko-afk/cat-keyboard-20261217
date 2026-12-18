import struct, zlib, math, os

W = H = 1024
buf = bytearray(W * H * 3)

def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = c[0]; buf[i + 1] = c[1]; buf[i + 2] = c[2]

def hline(x0, x1, y, c):
    if y < 0 or y >= H:
        return
    for x in range(max(0, int(x0)), min(W, int(x1) + 1)):
        i = (y * W + x) * 3
        buf[i] = c[0]; buf[i + 1] = c[1]; buf[i + 2] = c[2]

def blend(x, y, c, k):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = int(buf[i] + (c[0] - buf[i]) * k)
        buf[i + 1] = int(buf[i + 1] + (c[1] - buf[i + 1]) * k)
        buf[i + 2] = int(buf[i + 2] + (c[2] - buf[i + 2]) * k)

def ell(cx, cy, rx, ry, c):
    for y in range(max(0, int(cy - ry)), min(H - 1, int(cy + ry)) + 1):
        t = (y - cy) / ry
        if t > 1 or t < -1:
            continue
        w = rx * math.sqrt(1 - t * t)
        hline(cx - w, cx + w, y, c)

def glow(cx, cy, rx, ry, c, k):
    for y in range(max(0, int(cy - ry)), min(H - 1, int(cy + ry)) + 1):
        t = (y - cy) / ry
        if t > 1 or t < -1:
            continue
        w = rx * math.sqrt(1 - t * t)
        for x in range(max(0, int(cx - w)), min(W - 1, int(cx + w)) + 1):
            blend(x, y, c, k)

def poly(pts, c):
    ys = [p[1] for p in pts]
    for y in range(max(0, int(min(ys))), min(H - 1, int(max(ys))) + 1):
        xs = []
        n = len(pts)
        for i in range(n):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            hline(xs[k], xs[k + 1], y, c)

def rrect(x0, y0, x1, y1, r, c):
    for y in range(max(0, int(y0)), min(H - 1, int(y1)) + 1):
        if y < y0 + r:
            d = (y0 + r) - y
            w = math.sqrt(max(0.0, r * r - d * d))
            hline(x0 + r - w, x1 - r + w, y, c)
        elif y > y1 - r:
            d = y - (y1 - r)
            w = math.sqrt(max(0.0, r * r - d * d))
            hline(x0 + r - w, x1 - r + w, y, c)
        else:
            hline(x0, x1, y, c)

def tline(x0, y0, x1, y1, r, c):
    d = math.hypot(x1 - x0, y1 - y0)
    n = max(1, int(d / max(1.0, r * 0.55)))
    for i in range(n + 1):
        t = i / n
        ell(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r, r, c)

def pquad(cx, cy, w, h, a):
    ca, sa = math.cos(a), math.sin(a)
    pts = []
    for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        pts.append((cx + dx * ca - dy * sa, cy + dx * sa + dy * ca))
    return pts

def bg():
    for y in range(H):
        t = y / H
        hline(0, W - 1, y, (int(13 + 9 * t), int(40 + 18 * t), int(46 + 16 * t)))

MON = (34, 42, 50)
MOND = (20, 26, 32)
SCR = (170, 234, 198)
BAR = (26, 66, 64)
ORG = (242, 148, 58)

def monitor():
    rrect(577, 102, 973, 478, 26, MOND)
    rrect(585, 110, 965, 470, 22, MON)
    rrect(602, 127, 948, 453, 14, SCR)

def rnd(i):
    return (math.sin(i * 12.9898) * 43758.5453) % 1.0

def gibberish():
    for r in range(9):
        y = 150 + r * 32
        if r == 4:
            rrect(622, y, 928, y + 15, 6, ORG)
            continue
        x = 622
        k = 0
        while x < 900:
            w = 16 + int(rnd(r * 31 + k) * 42)
            if x + w > 916:
                w = 916 - x
            h = 9 + int(rnd(r * 17 + k) * 6)
            rrect(x, y, x + w, y + h, 4, BAR)
            x += w + 10 + int(rnd(r * 7 + k) * 14)
            k += 1

BOD = (128, 140, 162)
DARK = (44, 50, 66)

def tail():
    pts = [(610, 730), (742, 716), (852, 660), (902, 578)]
    for i in range(len(pts) - 1):
        tline(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 36, DARK)
    for i in range(len(pts) - 1):
        tline(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 29, BOD)

CRM = (243, 230, 198)
PNK = (236, 152, 170)
WHT = (250, 250, 248)
STR = (86, 96, 118)
WHK = (225, 228, 235)

EARL = [(272, 238), (368, 192), (238, 82)]
EARR = [(528, 238), (432, 192), (562, 82)]

def tsc(pts, cx, cy, s):
    return [(cx + (p[0] - cx) * s, cy + (p[1] - cy) * s) for p in pts]

def cat():
    ell(400, 600, 273, 258, DARK)
    ell(400, 600, 265, 250, BOD)
    ell(400, 645, 118, 126, CRM)
    for a, b in [((565, 520), (616, 502)), ((588, 572), (640, 556)), ((545, 586), (610, 576))]:
        tline(a[0], a[1], b[0], b[1], 8, STR)
    for pts in (EARL, EARR):
        cx = sum(p[0] for p in pts) / 3
        cy = sum(p[1] for p in pts) / 3
        poly(tsc(pts, cx, cy, 1.14), DARK)
        poly(pts, BOD)
    ell(400, 360, 193, 193, DARK)
    ell(400, 360, 185, 185, BOD)
    for pts in (EARL, EARR):
        cx = sum(p[0] for p in pts) / 3
        cy = sum(p[1] for p in pts) / 3
        poly(tsc(pts, cx, cy, 0.55), PNK)
    tline(345, 208, 345, 248, 8, STR)
    tline(400, 200, 400, 244, 8, STR)
    tline(455, 208, 455, 248, 8, STR)
    face()

def face():
    for cx in (330, 470):
        ell(cx, 362, 56, 66, DARK)
        ell(cx, 362, 50, 60, WHT)
    ell(318, 346, 15, 18, DARK)
    ell(458, 346, 15, 18, DARK)
    ell(313, 338, 4, 4, WHT)
    ell(453, 338, 4, 4, WHT)
    tline(292, 272, 350, 258, 7, DARK)
    tline(450, 258, 508, 272, 7, DARK)
    poly([(386, 424), (414, 424), (400, 440)], PNK)
    ell(400, 470, 13, 16, DARK)
    for a, b in [((258, 438), (168, 420)), ((256, 462), (162, 462)), ((258, 486), (170, 504)),
                 ((542, 438), (596, 424)), ((544, 462), (598, 462)), ((542, 486), (594, 500))]:
        tline(a[0], a[1], b[0], b[1], 4, WHK)
SLA = (52, 58, 66)
SLAD = (28, 32, 40)
KEY = (233, 222, 196)
ORG = (242, 148, 58)

def keyboard():
    poly([(146, 756), (878, 756), (970, 956), (54, 956)], SLAD)
    poly([(150, 760), (874, 760), (964, 952), (60, 952)], SLA)
    rows = [(13, 42, 30, 50, 776), (12, 52, 34, 61, 818), (11, 62, 38, 72, 864), (10, 72, 40, 83, 908)]
    for n, w, h, gap, y in rows:
        x0 = (W - (n * gap - (gap - w))) / 2
        for k in range(n):
            rrect(x0 + k * gap, y, x0 + k * gap + w, y + h, min(9, h // 3), KEY)
    # orange pressed key: immediately right of planted paw (toe at x=362), slightly lower than row 0
    rrect(362, 790, 404, 820, 9, ORG)
    # two popped keys above keyboard top edge near planted paw (x~330)
    poly(pquad(310, 740, 40, 26, 0.35), KEY)
    poly(pquad(355, 735, 36, 24, -0.4), KEY)

def planted():
    tline(475, 655, 345, 792, 30, DARK)
    tline(475, 655, 345, 792, 23, BOD)
    ell(475, 655, 36, 36, BOD)
    ell(330, 800, 68, 42, DARK)
    ell(330, 800, 62, 36, BOD)
    tline(314, 768, 314, 788, 3, DARK)
    tline(346, 768, 346, 788, 3, DARK)
    for x in (298, 330, 362):
        ell(x, 818, 8, 7, PNK)

def raised():
    tline(575, 498, 630, 340, 30, DARK)
    tline(575, 498, 630, 340, 23, BOD)
    ell(640, 300, 62, 52, DARK)
    ell(640, 300, 56, 46, BOD)
    ell(640, 318, 20, 13, PNK)
    for x in (616, 640, 664):
        ell(x, 282, 9, 8, PNK)

def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += buf[y * W * 3:(y + 1) * W * 3]
    def chunk(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(bytes(raw), 9))
           + chunk(b'IEND', b''))
    open(path, 'wb').write(png)

def main():
    bg()
    glow(720, 320, 430, 340, (140, 220, 190), 0.20)
    monitor()
    gibberish()
    tail()
    cat()
    keyboard()
    planted()
    raised()
    out = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, 'entry.png')
    write_png(p)
    print(p, os.path.getsize(p))

main()
