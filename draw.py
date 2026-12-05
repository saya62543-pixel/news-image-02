#!/usr/bin/env python3
"""Draw 'The World in One Day' - Saturday 5 December 2026, 1024x1024.
Original layout drawn from scratch with Pillow. All text is my own wording;
facts are from news reports dated 5 December 2026 (see sources on the image).
Deterministic: no randomness, no timestamps, fixed fonts.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)
CARD = (255, 253, 246)
INK = (18, 35, 63)
NAVY = (18, 35, 63)
RED = (179, 39, 30)
TEAL = (14, 110, 107)
BORDER = (216, 208, 184)
MUTED = (90, 92, 88)
SEA = (220, 235, 232)
LAND = (183, 207, 158)
LAND_LINE = (140, 168, 120)

FD = "/usr/share/fonts/truetype/dejavu/"
F_BIG = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 54)
F_MED = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 19)
F_MED_SM = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 16)
F_SM = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 15)
F_XS = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 11)
F_TINY = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 10)
F_BODY = ImageFont.truetype(FD + "DejaVuSans.ttf", 12)
F_BODY_SM = ImageFont.truetype(FD + "DejaVuSans.ttf", 11)
F_SRC = ImageFont.truetype(FD + "DejaVuSans.ttf", 10)
F_SERIF = ImageFont.truetype(FD + "DejaVuSerif.ttf", 17)
F_KICK = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 10)
F_NUM = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 26)
F_NUMLBL = ImageFont.truetype(FD + "DejaVuSans.ttf", 10)

BADGE_FILL = {
    "CONFIRMED": (30, 125, 50),
    "OFFICIAL": (31, 93, 168),
    "CLAIM": (179, 39, 30),
    "REPORTED": (146, 110, 20),
    "TODAY": (106, 62, 150),
}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(x, y, label):
    w = d.textlength(label, font=F_TINY) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=BADGE_FILL[label])
    d.text((x + 6, y + 2), label, font=F_TINY, fill=(255, 255, 255))
    return w


def num_disc(x, y, n):
    d.ellipse([x, y, x + 22, y + 22], fill=RED)
    t = str(n)
    tw = d.textlength(t, font=F_XS)
    d.text((x + (22 - tw) / 2, y + 4), t, font=F_XS, fill=(255, 255, 255))


def card(x, y, w, h, n, kicker, headline, body, source, blabel, art, art_h=62, hfont=None, lh=21,
         bfont=None, blh=15):
    hfont = hfont or F_MED
    bfont = bfont or F_BODY
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=CARD, outline=BORDER, width=1)
    art(x + 1, y + 1, w - 2, art_h)
    num_disc(x + 8, y + 8, n)
    tx = x + 12
    ty = y + art_h + 10
    d.text((tx, ty), kicker, font=F_KICK, fill=RED)
    ty += 15
    for ln in wrap(headline, hfont, w - 24):
        d.text((tx, ty), ln, font=hfont, fill=INK)
        ty += lh
    ty += 2
    max_lines = max(0, (y + h - 34 - ty) // blh)
    for ln in wrap(body, bfont, w - 24)[:max_lines]:
        d.text((tx, ty), ln, font=bfont, fill=(52, 54, 60))
        ty += blh
    d.text((tx, y + h - 26), source, font=F_SRC, fill=MUTED)
    badge(x + w - 86, y + h - 28, blabel)


# ---------------- illustrations (simple flat shapes) ----------------
def art_jet(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 90, 130))
    d.rectangle([x, y + 42, x + w, y + h], fill=(32, 68, 104))
    d.ellipse([x + w - 52, y + 6, x + w - 24, y + 34], fill=(240, 200, 90))
    cx, cy = x + w // 2, y + 26
    # fuselage: thin body, nose right
    d.polygon([(cx - 58, cy - 2), (cx + 40, cy - 4), (cx + 62, cy), (cx + 40, cy + 4),
               (cx - 58, cy + 4)], fill=(235, 238, 240))
    # tail fin
    d.polygon([(cx - 52, cy - 2), (cx - 38, cy - 18), (cx - 28, cy - 2)], fill=(235, 238, 240))
    # swept wing
    d.polygon([(cx - 6, cy + 2), (cx + 14, cy + 2), (cx + 30, cy + 16), (cx + 8, cy + 14)],
              fill=(210, 216, 220))
    for sx in (x + 20, x + 90, x + 180, x + 250):
        d.ellipse([sx, y + 50, sx + 5, y + 55], fill=(255, 255, 255))


def art_satellite(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 48))
    for sx, sy in ((x + 22, y + 10), (x + 80, y + 26), (x + 150, y + 6), (x + 230, y + 22), (x + 280, y + 10)):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # horizon band at the bottom of the art box (Earth below)
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(46, 90, 140))
    sx, sy = x + w // 2 - 40, y + 14
    d.rectangle([sx, sy, sx + 80, sy + 14], fill=(120, 130, 150))
    d.rectangle([sx + 32, sy + 14, sx + 48, sy + 28], fill=(200, 210, 220))
    d.rectangle([sx - 52, sy + 2, sx, sy + 26], fill=(70, 110, 180))
    d.rectangle([sx + 80, sy + 2, sx + 132, sy + 26], fill=(70, 110, 180))
    # missile arc, kept inside the art box
    d.arc([x + 24, y + 4, x + w - 24, y + h - 4], start=205, end=335, fill=(240, 200, 90), width=3)


def art_tower(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    d.rectangle([x + 30, y + 10, x + 110, y + h], fill=(52, 68, 92))
    for wy in range(y + 16, y + h - 6, 12):
        for wx in (x + 40, x + 62, x + 84):
            d.rectangle([wx, wy, wx + 12, wy + 6], fill=(240, 200, 90))
    d.rectangle([x + 130, y + 26, x + 210, y + h], fill=(38, 52, 72))
    for wy in range(y + 32, y + h - 6, 12):
        for wx in (x + 140, x + 162, x + 184):
            d.rectangle([wx, wy, wx + 12, wy + 6], fill=(180, 200, 220))
    pts = [(x + 225, y + 12), (x + 250, y + 26), (x + 272, y + 22), (x + 300, y + 44)]
    d.line(pts, fill=RED, width=4)
    d.polygon([(x + 300, y + 44), (x + 288, y + 40), (x + 298, y + 56)], fill=RED)


def art_fire(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 46))
    d.rectangle([x + 20, y + int(h * 0.62), x + w - 20, y + h], fill=(70, 70, 78))
    cx = x + w // 2
    d.ellipse([cx - 18, y + 2, cx + 18, y + int(h * 0.8)], fill=(240, 120, 30))
    d.ellipse([cx - 9, y + int(h * 0.32), cx + 9, y + int(h * 0.8)], fill=(250, 200, 60))


def art_ballot(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 110, 107))
    cx = x + w // 2
    d.rectangle([cx - 40, y + int(h * 0.42), cx + 40, y + h - 2], fill=(240, 236, 220))
    d.rectangle([cx - 50, y + int(h * 0.2), cx + 50, y + int(h * 0.42)], fill=(200, 192, 168))
    d.line([(cx - 20, y + int(h * 0.62)), (cx - 6, y + int(h * 0.85)), (cx + 22, y + int(h * 0.42))],
           fill=TEAL, width=5)


def art_building(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 168))
    d.rectangle([x + 40, y + 4, x + w - 40, y + h], fill=(120, 100, 80))
    for wy in range(y + 8, y + h - 3, 10):
        for wx in range(x + 48, x + w - 52, 22):
            d.rectangle([wx, wy, wx + 12, wy + 5], fill=(245, 240, 220))
    cx = x + w // 2
    d.polygon([(cx - 8, y + int(h * 0.55)), (cx + 8, y + int(h * 0.55)), (cx, y + int(h * 0.85))],
              fill=(240, 200, 60))


def art_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 84, 66))
    d.polygon([(x, y + h), (x + 60, y + 4), (x + 120, y + h)], fill=(140, 120, 92))
    d.polygon([(x + 90, y + h), (x + 160, y + 2), (x + w, y + h)], fill=(120, 102, 78))
    d.rectangle([x + 150, y + int(h * 0.66), x + 178, y + h], fill=(60, 52, 40))
    d.ellipse([x + w - 40, y + 4, x + w - 14, y + int(h * 0.62)], fill=(240, 200, 90))


def art_crown(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 35, 63))
    cx, cy = x + w // 2, y + h // 2
    d.polygon([(cx - 46, cy + 10), (cx - 46, cy - 10), (cx - 20, cy + 2), (cx, cy - 14),
               (cx + 20, cy + 2), (cx + 46, cy - 10), (cx + 46, cy + 10)], fill=(201, 162, 39))
    d.rectangle([cx - 46, cy + 12, cx + 46, cy + 16], fill=(201, 162, 39))


def art_sun(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 220, 150))
    cx = x + w // 2
    d.ellipse([cx - 18, y + 2, cx + 18, y + int(h * 0.72)], fill=(240, 120, 30))
    d.rectangle([x + 16, y + int(h * 0.78), x + w - 16, y + h], fill=(190, 120, 60))


def art_check(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(31, 93, 168))
    d.rectangle([x + 24, y + 5, x + w - 24, y + h - 5], fill=(255, 255, 255))
    d.line([(x + 44, y + int(h * 0.55)), (x + w // 2 - 6, y + int(h * 0.78)), (x + w - 52, y + int(h * 0.3))],
           fill=TEAL, width=5)


def art_chip(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 68, 92))
    cx = x + w // 2
    d.rectangle([cx - 28, y + 5, cx + 28, y + h - 5], fill=(200, 210, 220))
    d.rectangle([cx - 14, y + int(h * 0.32), cx + 14, y + int(h * 0.68)], fill=(52, 68, 92))
    for px in range(cx - 22, cx + 26, 12):
        d.line([(px, y + 1), (px, y + 5)], fill=(200, 210, 220), width=3)
        d.line([(px, y + h - 5), (px, y + h - 1)], fill=(200, 210, 220), width=3)


# ---------------- masthead ----------------
MX = 28
d.text((MX, 12), "THE WORLD IN ONE DAY", font=ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 20), fill=RED)
d.text((MX + 560, 16), "23 STORIES  ·  5 CONTINENTS  ·  TIMES UTC", font=F_XS, fill=NAVY)
d.text((MX, 38), "Saturday 5 December 2026", font=F_BIG, fill=INK)
d.text((MX, 104), "F-16 down near Hormuz  ·  China tests satellite weapon  ·  Nvidia chief quits",
       font=F_SERIF, fill=(52, 54, 60))
d.line([(MX, 132), (W - MX, 132)], fill=RED, width=3)

# ---------------- numbers strip ----------------
NUMBERS = [
    ("1", "F-16 down, pilot rescued", F_NUM),
    ("26", "killed in China tunnel fire", F_NUM),
    ("23", "migrants die", F_NUM),
    ("$1.5tn", "Trump defence budget ask", F_MED),
    ("1.1m", "Gambia voters today", F_MED),
]
nx, ny, nw, nh, gap = MX, 142, 186, 44, 6
for i, (num, lbl, nf) in enumerate(NUMBERS):
    x = nx + i * (nw + gap)
    d.rounded_rectangle([x, ny, x + nw, ny + nh], radius=3, fill=CARD, outline=BORDER, width=1)
    num_w = d.textlength(num, font=nf)
    d.text((x + 10, ny + 6), num, font=nf, fill=RED)
    lx = x + 10 + num_w + 8
    for j, ln in enumerate(wrap(lbl, F_NUMLBL, x + nw - 8 - lx)):
        d.text((lx, ny + 6 + j * 13), ln, font=F_NUMLBL, fill=INK)

# ---------------- timeline strip ----------------
ty = 194
d.rectangle([MX, ty, W - MX, ty + 26], fill=NAVY)
d.text((MX + 10, ty + 6), "THE DAY IN UTC", font=F_XS, fill=(240, 200, 90))
TL_ITEMS = [
    "00:47  Nvidia probe widens",
    "01:09  Leaflets over Havana",
    "02:38  Australia bushfire warning",
    "05:33  Tunnel fire kills 26",
    "06:00  Gaza force, Qatar–Trump",
]
tl = "    •    ".join(TL_ITEMS)
while d.textlength(tl, font=F_SRC) > 800 and "    •    " in tl:
    tl = tl.rsplit("    •    ", 1)[0]
d.text((MX + 150, ty + 6), tl, font=F_SRC, fill=(255, 255, 255))

# ---------------- lead row ----------------
LY, LH = 228, 228
CW = 312
card(MX, LY, CW, LH, 1, "USA  ·  HORMUZ", "F-16 down near Hormuz; pilot rescued",
     "A US fighter jet goes down off Oman. A drone boat recovers the pilot. Trump: the pilot is “in good shape”.",
     "BBC / Al Jazeera", "CONFIRMED", art_jet)
card(MX + CW + 8, LY, CW, LH, 2, "CHINA  ·  SPACE", "China tests satellite weapon on a missile",
     "Reuters: China tried to shoot down a missile launched from Earth with a weapon fired from an orbiting satellite.",
     "Reuters", "REPORTED", art_satellite)
card(MX + 2 * (CW + 8), LY, CW, LH, 3, "USA  ·  TECH", "Nvidia chief quits; filing in doubt",
     "Jensen Huang quits as Nvidia CEO after affairs surface. The firm says it cannot file its quarterly report, citing “material weaknesses”.",
     "FT / BBC", "CONFIRMED", art_tower)

# ---------------- second row ----------------
RY, RH = 464, 168
RW = 234
card(MX, RY, RW, RH, 4, "CHINA  ·  DISASTER", "Tunnel fire kills 26",
     "Fire breaks out in a Chinese traffic tunnel; 26 dead.", "AP", "REPORTED", art_fire, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + RW + 8, RY, RW, RH, 5, "GAMBIA  ·  VOTE", "Gambia votes today",
     "1.1m voters; Barrow seeks a third term.", "Wire reports", "TODAY", art_ballot, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + 2 * (RW + 8), RY, RW, RH, 6, "THAILAND  ·  CRIME", "Mall shooting kills woman",
     "Student opens fire in a Suphanburi mall; a pregnant woman, 26, is killed.", "Inshorts", "REPORTED", art_building, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + 3 * (RW + 8), RY, RW, RH, 7, "PAKISTAN  ·  HOSTAGES", "Militants seize mine camp",
     "Separatists attack a Barrick camp; hostages include two Australians.", "ABC Australia", "REPORTED", art_mine, 36, F_MED_SM, 18, F_BODY_SM, 14)

# ---------------- third row ----------------
TY2, TH = 640, 164
card(MX, TY2, RW, TH, 8, "UK  ·  AI", "King Charles sets AI principles",
     "The King and tech leaders unveil principles on AI risks.", "Wire reports", "CONFIRMED", art_crown, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + RW + 8, TY2, RW, TH, 9, "AUSTRALIA  ·  WEATHER", "Southeast braces for bushfires",
     "A second day of heatwave brings high fire danger to NSW.", "Reuters", "CONFIRMED", art_sun, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + 2 * (RW + 8), TY2, RW, TH, 10, "NEW ZEALAND  ·  POLITICS", "Recount confirms Labour win",
     "A recount in a tight seat confirms Labour; Luxon still short.", "Reuters", "OFFICIAL", art_check, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + 3 * (RW + 8), TY2, RW, TH, 11, "USA  ·  TECH", "OpenAI flat; TSMC adds $100bn",
     "OpenAI revenue stuck near $50bn; TSMC adds $100bn in Arizona.", "TechCrunch", "CONFIRMED", art_chip, 36, F_MED_SM, 18, F_BODY_SM, 14)

# ---------------- bottom block: map + also list ----------------
BY = 812
d.rounded_rectangle([MX, BY, MX + 470, BY + 146], radius=4, fill=CARD, outline=BORDER, width=1)
d.text((MX + 12, BY + 8), "WHERE IT HAPPENED", font=F_KICK, fill=INK)
d.text((MX + 300, BY + 8), "PINS 1–11", font=F_SRC, fill=MUTED)
map_x, map_y, map_w, map_h = MX + 12, BY + 28, 446, 110
d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=SEA)


def ll(lon, lat):
    return (map_x + (lon + 180) / 360 * map_w, map_y + (90 - lat) / 180 * map_h)


CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76), (-75, 72), (-65, 60),
     (-55, 47), (-60, 45), (-70, 42), (-75, 35), (-80, 26), (-85, 30), (-90, 21), (-95, 19),
     (-105, 20), (-115, 28), (-125, 40), (-125, 48), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-80, -5), (-80, -15), (-70, -20), (-70, -30), (-65, -40), (-70, -50),
     (-65, -55), (-55, -35), (-50, -30), (-40, -20), (-35, -8), (-40, -3), (-50, 0), (-60, 5), (-70, 10)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (40, 20), (43, 12),
     (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (32, -28), (25, -33), (18, -35),
     (15, -25), (12, -15), (13, -5), (9, 4), (-8, 5), (-15, 12)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 60), (25, 65),
     (30, 70), (35, 68), (40, 65), (45, 60), (40, 55), (35, 50), (30, 46), (25, 40), (20, 40),
     (15, 44), (10, 44), (5, 43), (0, 40), (-5, 36)],
    [(40, 65), (50, 70), (60, 72), (75, 73), (90, 75), (110, 76), (130, 72), (150, 70), (170, 68),
     (178, 65), (170, 60), (160, 55), (150, 50), (140, 45), (135, 40), (130, 35), (127, 33),
     (122, 30), (120, 25), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
     (80, 15), (75, 8), (70, 20), (65, 25), (60, 25), (55, 26), (50, 28), (45, 25), (40, 20),
     (35, 15), (40, 12), (43, 12)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32), (135, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -15),
     (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
]
for poly in CONTINENTS:
    d.polygon([ll(lon, lat) for lon, lat in poly], fill=LAND, outline=LAND_LINE)

PINS = {
    1: (56, 26), 2: (116, 40), 3: (-122, 37), 4: (104, 30), 5: (-16, 13),
    6: (100, 14), 7: (67, 25), 8: (-1, 52), 9: (151, -34), 10: (174, -41), 11: (-112, 33),
}
for n, (lon, lat) in PINS.items():
    px, py = ll(lon, lat)
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
    t = str(n)
    tw = d.textlength(t, font=F_TINY)
    d.text((px - tw / 2, py - 5), t, font=F_TINY, fill=(255, 255, 255))

# also list, two columns, one line each; truncate at word boundaries
lx = MX + 482
d.rounded_rectangle([lx, BY, W - MX, BY + 146], radius=4, fill=CARD, outline=BORDER, width=1)
d.text((lx + 12, BY + 8), "ALSO ON SATURDAY 5 DECEMBER", font=F_KICK, fill=INK)
ALSO_L = [
    ("12", "LEBANON", "Beirut clashes; 17 held"),
    ("13", "QATAR", "Emir meets Trump in Riyadh"),
    ("14", "GAZA", "Force “in 30–60 days”"),
    ("15", "SYRIA", "Israeli forces kill six"),
    ("16", "PHILIPPINES", "ICC death-squad case"),
    ("17", "AFRICA", "23 migrants die, incl. 4 kids"),
]
ALSO_R = [
    ("18", "USA", "Fort Hood execution goes ahead"),
    ("19", "USA", "Man shot by ICE officer in Texas"),
    ("20", "UK", "Reddit drops £14.47m appeal"),
    ("21", "USA", "Trump’s $1.5tn defence ask"),
    ("22", "CUBA", "Leaflets dropped over Havana"),
    ("23", "SPORT", "Australia v NZ for Oceania title"),
]


def also_col(items, cx, cw):
    ay = BY + 30
    for n, place, txt in items:
        d.text((cx, ay), n, font=F_XS, fill=RED)
        px = cx + 20
        d.text((px, ay), place, font=F_XS, fill=INK)
        tx = px + d.textlength(place, font=F_XS) + 6
        words = txt.split()
        while words and d.textlength(" ".join(words), font=F_SRC) > cx + cw - tx:
            words.pop()
        d.text((tx, ay), " ".join(words), font=F_SRC, fill=(52, 54, 60))
        ay += 14


also_col(ALSO_L, lx + 12, 232)
also_col(ALSO_R, lx + 248, 232)

# ---------------- footer ----------------
fy = 966
d.rectangle([MX, fy, W - MX, fy + 26], fill=(242, 226, 214))
d.text((MX + 8, fy + 5), "DATE CHECK — NOT 5 DECEMBER, SO LEFT OUT:", font=F_XS, fill=RED)
dc = "Bolton sentenced (4 Dec)  ·  Papua toll 62 (4 Dec)  ·  India repo 6.00% (4 Dec)  ·  Sarov blast (4 Dec)  ·  González returns (3 Dec)  ·  Gaza force announced (3 Dec)  ·  Kim home from China (4 Dec)"
d.text((MX + 8, fy + 17), dc, font=F_SRC, fill=INK)
d.text((MX, fy + 32), "CONFIRMED 2+ outlets   ·   OFFICIAL government / agency / court   ·   CLAIM one side, unverified   ·   REPORTED single source   ·   TODAY scheduled for 5 Dec",
       font=F_SRC, fill=MUTED)
d.text((MX, fy + 46), "THE WORLD IN ONE DAY — Saturday 5 December 2026  ·  23 stories  ·  sources as labelled  ·  Drawings are illustrations, not photos",
       font=F_SRC, fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
