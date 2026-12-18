import struct, zlib, math, os

CANVAS_W = CANVAS_H = 1024
pixels = bytearray(CANVAS_W * CANVAS_H * 3)

def set_pixel(x, y, color):
    if 0 <= x < CANVAS_W and 0 <= y < CANVAS_H:
        idx = (y * CANVAS_W + x) * 3
        pixels[idx] = color[0]
        pixels[idx + 1] = color[1]
        pixels[idx + 2] = color[2]

def draw_hline(x0, x1, y, color):
    if y < 0 or y >= CANVAS_H:
        return
    for x in range(max(0, int(x0)), min(CANVAS_W, int(x1) + 1)):
        idx = (y * CANVAS_W + x) * 3
        pixels[idx] = color[0]
        pixels[idx + 1] = color[1]
        pixels[idx + 2] = color[2]

def blend_pixel(x, y, color, factor):
    if 0 <= x < CANVAS_W and 0 <= y < CANVAS_H:
        idx = (y * CANVAS_W + x) * 3
        pixels[idx] = int(pixels[idx] + (color[0] - pixels[idx]) * factor)
        pixels[idx + 1] = int(pixels[idx + 1] + (color[1] - pixels[idx + 1]) * factor)
        pixels[idx + 2] = int(pixels[idx + 2] + (color[2] - pixels[idx + 2]) * factor)

def draw_ellipse(cx, cy, rx, ry, color):
    for y in range(max(0, int(cy - ry)), min(CANVAS_H - 1, int(cy + ry)) + 1):
        t = (y - cy) / ry
        if t > 1 or t < -1:
            continue
        w = rx * math.sqrt(1 - t * t)
        draw_hline(cx - w, cx + w, y, color)

def draw_glow_ellipse(cx, cy, rx, ry, color, strength):
    for y in range(max(0, int(cy - ry)), min(CANVAS_H - 1, int(cy + ry)) + 1):
        t = (y - cy) / ry
        if t > 1 or t < -1:
            continue
        w = rx * math.sqrt(1 - t * t)
        for x in range(max(0, int(cx - w)), min(CANVAS_W - 1, int(cx + w)) + 1):
            blend_pixel(x, y, color, strength)

def draw_polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(max(0, int(min(ys))), min(CANVAS_H - 1, int(max(ys))) + 1):
        xs = []
        n = len(points)
        for i in range(n):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            draw_hline(xs[k], xs[k + 1], y, color)

def draw_rounded_rect(x0, y0, x1, y1, radius, color):
    for y in range(max(0, int(y0)), min(CANVAS_H - 1, int(y1)) + 1):
        if y < y0 + radius:
            d = (y0 + radius) - y
            w = math.sqrt(max(0.0, radius * radius - d * d))
            draw_hline(x0 + radius - w, x1 - radius + w, y, color)
        elif y > y1 - radius:
            d = y - (y1 - radius)
            w = math.sqrt(max(0.0, radius * radius - d * d))
            draw_hline(x0 + radius - w, x1 - radius + w, y, color)
        else:
            draw_hline(x0, x1, y, color)

def draw_thick_line(x0, y0, x1, y1, radius, color):
    dist = math.hypot(x1 - x0, y1 - y0)
    steps = max(1, int(dist / max(1.0, radius * 0.55)))
    for i in range(steps + 1):
        t = i / steps
        draw_ellipse(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, radius, radius, color)

def rotated_rect(cx, cy, w, h, angle):
    ca, sa = math.cos(angle), math.sin(angle)
    pts = []
    for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        pts.append((cx + dx * ca - dy * sa, cy + dx * sa + dy * ca))
    return pts

def pseudo_random(seed):
    return (math.sin(seed * 12.9898) * 43758.5453) % 1.0

# --- Colors ---
ROOM_TOP = (13, 40, 46)
ROOM_BOTTOM = (22, 58, 62)
MONITOR_DARK = (20, 26, 32)
MONITOR_BODY = (34, 42, 50)
SCREEN_BG = (170, 234, 198)
BAR_COLOR = (26, 66, 64)
ORANGE = (242, 148, 58)
CAT_BODY = (128, 140, 162)
CAT_DARK = (44, 50, 66)
CREAM = (243, 230, 198)
PINK = (236, 152, 170)
WHITE = (250, 250, 248)
STRIPE = (86, 96, 118)
KEY_WHITE = (225, 228, 235)
SLAB = (52, 58, 66)
SLAB_DARK = (28, 32, 40)
KEY_TOP = (233, 222, 196)

# Ear shapes (relative)
LEFT_EAR = [(272, 238), (368, 192), (238, 82)]
RIGHT_EAR = [(528, 238), (432, 192), (562, 82)]

def scale_points(points, cx, cy, scale):
    return [(cx + (p[0] - cx) * scale, cy + (p[1] - cy) * scale) for p in points]

# --- Scene Components ---

def draw_background():
    for y in range(CANVAS_H):
        t = y / CANVAS_H
        r = int(ROOM_TOP[0] + (ROOM_BOTTOM[0] - ROOM_TOP[0]) * t)
        g = int(ROOM_TOP[1] + (ROOM_BOTTOM[1] - ROOM_TOP[1]) * t)
        b = int(ROOM_TOP[2] + (ROOM_BOTTOM[2] - ROOM_TOP[2]) * t)
        draw_hline(0, CANVAS_W - 1, y, (r, g, b))

def draw_monitor():
    draw_rounded_rect(577, 102, 973, 478, 26, MONITOR_DARK)
    draw_rounded_rect(585, 110, 965, 470, 22, MONITOR_BODY)
    draw_rounded_rect(602, 127, 948, 453, 14, SCREEN_BG)

def draw_gibberish():
    for row in range(9):
        y = 150 + row * 32
        if row == 4:
            draw_rounded_rect(622, y, 928, y + 15, 6, ORANGE)
            continue
        x = 622
        k = 0
        while x < 900:
            w = 16 + int(pseudo_random(row * 31 + k) * 42)
            if x + w > 916:
                w = 916 - x
            h = 9 + int(pseudo_random(row * 17 + k) * 6)
            draw_rounded_rect(x, y, x + w, y + h, 4, BAR_COLOR)
            x += w + 10 + int(pseudo_random(row * 7 + k) * 14)
            k += 1

def draw_tail():
    pts = [(610, 730), (742, 716), (852, 660), (902, 578)]
    for i in range(len(pts) - 1):
        draw_thick_line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], 36, CAT_DARK)
    for i in range(len(pts) - 1):
        draw_thick_line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], 29, CAT_BODY)

def draw_cat_body():
    # Body
    draw_ellipse(400, 600, 273, 258, CAT_DARK)
    draw_ellipse(400, 600, 265, 250, CAT_BODY)
    # Chest
    draw_ellipse(400, 645, 118, 126, CREAM)
    # Stripes on body
    for a, b in [((565, 520), (616, 502)), ((588, 572), (640, 556)), ((545, 586), (610, 576))]:
        draw_thick_line(a[0], a[1], b[0], b[1], 8, STRIPE)
    # Ears (outer dark, inner body)
    for ear in (LEFT_EAR, RIGHT_EAR):
        cx = sum(p[0] for p in ear) / 3
        cy = sum(p[1] for p in ear) / 3
        draw_polygon(scale_points(ear, cx, cy, 1.14), CAT_DARK)
        draw_polygon(ear, CAT_BODY)
    # Head
    draw_ellipse(400, 360, 193, 193, CAT_DARK)
    draw_ellipse(400, 360, 185, 185, CAT_BODY)
    # Inner ears (pink)
    for ear in (LEFT_EAR, RIGHT_EAR):
        cx = sum(p[0] for p in ear) / 3
        cy = sum(p[1] for p in ear) / 3
        draw_polygon(scale_points(ear, cx, cy, 0.55), PINK)
    # Whiskers
    draw_thick_line(345, 208, 345, 248, 8, STRIPE)
    draw_thick_line(400, 200, 400, 244, 8, STRIPE)
    draw_thick_line(455, 208, 455, 248, 8, STRIPE)
    draw_face()

def draw_face():
    # Eyes
    for cx in (330, 470):
        draw_ellipse(cx, 362, 56, 66, CAT_DARK)
        draw_ellipse(cx, 362, 50, 60, WHITE)
    # Pupils
    draw_ellipse(318, 346, 15, 18, CAT_DARK)
    draw_ellipse(458, 346, 15, 18, CAT_DARK)
    # Highlights
    draw_ellipse(313, 338, 4, 4, WHITE)
    draw_ellipse(453, 338, 4, 4, WHITE)
    # Eyebrows
    draw_thick_line(292, 272, 350, 258, 7, CAT_DARK)
    draw_thick_line(450, 258, 508, 272, 7, CAT_DARK)
    # Nose
    draw_polygon([(386, 424), (414, 424), (400, 440)], PINK)
    # Mouth
    draw_ellipse(400, 470, 13, 16, CAT_DARK)
    # Whisker lines
    for a, b in [((258, 438), (168, 420)), ((256, 462), (162, 462)), ((258, 486), (170, 504)),
                 ((542, 438), (596, 424)), ((544, 462), (598, 462)), ((542, 486), (594, 500))]:
        draw_thick_line(a[0], a[1], b[0], b[1], 4, KEY_WHITE)

def draw_keyboard():
    # Keyboard base
    draw_polygon([(146, 756), (878, 756), (970, 956), (54, 956)], SLAB_DARK)
    draw_polygon([(150, 760), (874, 760), (964, 952), (60, 952)], SLAB)
    # Key rows: (count, key_w, key_h, gap, y)
    rows = [(13, 42, 30, 50, 776), (12, 52, 34, 61, 818), (11, 62, 38, 72, 864), (10, 72, 40, 83, 908)]
    for count, kw, kh, gap, y in rows:
        x0 = (CANVAS_W - (count * gap - (gap - kw))) / 2
        for k in range(count):
            draw_rounded_rect(x0 + k * gap, y, x0 + k * gap + kw, y + kh, min(9, kh // 3), KEY_TOP)
    # Orange pressed key: right of planted paw (toe at x=362), slightly lower than row 0
    draw_rounded_rect(362, 790, 404, 820, 9, ORANGE)
    # Two popped keys above keyboard top edge near planted paw (x~330)
    draw_polygon(rotated_rect(310, 740, 40, 26, 0.35), KEY_TOP)
    draw_polygon(rotated_rect(355, 735, 36, 24, -0.4), KEY_TOP)

def draw_planted_paw():
    # Arm
    draw_thick_line(475, 655, 345, 792, 30, CAT_DARK)
    draw_thick_line(475, 655, 345, 792, 23, CAT_BODY)
    # Shoulder
    draw_ellipse(475, 655, 36, 36, CAT_BODY)
    # Paw
    draw_ellipse(330, 800, 68, 42, CAT_DARK)
    draw_ellipse(330, 800, 62, 36, CAT_BODY)
    # Paw pads (toe beans)
    draw_thick_line(314, 768, 314, 788, 3, CAT_DARK)
    draw_thick_line(346, 768, 346, 788, 3, CAT_DARK)
    for x in (298, 330, 362):
        draw_ellipse(x, 818, 8, 7, PINK)

def draw_raised_paw():
    # Arm
    draw_thick_line(575, 498, 630, 340, 30, CAT_DARK)
    draw_thick_line(575, 498, 630, 340, 23, CAT_BODY)
    # Paw
    draw_ellipse(640, 300, 62, 52, CAT_DARK)
    draw_ellipse(640, 300, 56, 46, CAT_BODY)
    # Paw pad
    draw_ellipse(640, 318, 20, 13, PINK)
    # Toe beans
    for x in (616, 640, 664):
        draw_ellipse(x, 282, 9, 8, PINK)

# --- PNG Output ---

def write_png(path):
    raw = bytearray()
    for y in range(CANVAS_H):
        raw.append(0)  # filter type 0
        raw += pixels[y * CANVAS_W * 3:(y + 1) * CANVAS_W * 3]
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', CANVAS_W, CANVAS_H, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(bytes(raw), 9))
           + chunk(b'IEND', b''))
    with open(path, 'wb') as f:
        f.write(png)

def compose_scene():
    draw_background()
    draw_glow_ellipse(720, 320, 430, 340, (140, 220, 190), 0.20)
    draw_monitor()
    draw_gibberish()
    draw_tail()
    draw_cat_body()
    draw_keyboard()
    draw_planted_paw()
    draw_raised_paw()

def main():
    compose_scene()
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'entry.png')
    write_png(out_path)
    print(out_path, os.path.getsize(out_path))

if __name__ == '__main__':
    main()