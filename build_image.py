#!/usr/bin/env python3
"""Build entry.png for news-image-20261126 (v2, 38 stories).

Renders the full Thursday 26 November 2026 news day as one 1024x1024
front page, following the winner template: big serif date masthead,
THE DAY IN UTC strip, THE DAY IN NUMBERS strip, 3 flat-illustration
leads with number banners, 10 fully-illustrated small tiles, and a
bottom band with a pinned world map, a dense 3-column index and a
DATE CHECK box. Every story carries an OFFICIAL / CONFIRMED /
REPORTED verification badge. Flat illustration throughout, no photos.

Deterministic: fixed palette, fixed fonts, fixed layout, no random
input, no timestamps. Two runs produce byte-identical PNG output.
Standard library + Pillow only (Pillow is the renderer; the entry
program main.py itself is stdlib-only and just copies entry.png).

Usage: python3 build_image.py  -> writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# ---- palette ---------------------------------------------------------
INK = (18, 22, 30)          # near-black text
PAPER = (250, 247, 240)     # warm newsprint
NAVY = (20, 33, 61)         # masthead / UTC band
NAVY2 = (28, 48, 88)
RED = (178, 34, 34)         # accent red
GOLD = (201, 162, 39)       # accent gold
TEAL = (15, 118, 110)
GREEN = (34, 120, 60)       # OFFICIAL badge
AMBER = (176, 124, 0)       # CONFIRMED badge
GREY = (110, 110, 110)      # REPORTED badge
RULE = (200, 192, 178)
SOFT = (238, 233, 222)      # soft panel fill
SKY = (168, 205, 225)
SAND = (232, 214, 178)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
MONO_B = lambda s: font("DejaVuSansMono-Bold.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines fitting `width` px."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, width, fill, leading=None, max_lines=None):
    """Draw wrapped text at xy; returns the y just below the last line."""
    x, y = xy
    if leading is None:
        leading = int(fnt.size * 1.22)
    lines = wrap(draw, text, fnt, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def badge(draw, x, y, kind):
    """Verification badge; returns width used."""
    colors = {"OFFICIAL": GREEN, "CONFIRMED": AMBER, "REPORTED": GREY}
    fnt = SANS_B(9)
    label = kind
    w = int(draw.textlength(label, font=fnt)) + 10
    h = 15
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=colors[kind])
    draw.text((x + 5, y + 2), label, font=fnt, fill=(255, 255, 255))
    return w


def chip(draw, x, y, text, fill, fg=(255, 255, 255), size=9):
    fnt = SANS_B(size)
    w = int(draw.textlength(text, font=fnt)) + 10
    h = size + 7
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=fill)
    draw.text((x + 5, y + 3), text, font=fnt, fill=fg)
    return w


def region_dot(draw, x, y, color, r=4):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=color, outline=(255, 255, 255))

# ---- data: the day ---------------------------------------------------
# Every story was first reported on Thursday 26 November 2026 (any
# time zone) and cross-checked against at least two independent
# outlets dated that day. Market figures verified separately.

LEADS = [
    {
        "banner": "7 WARHEAD TYPES",
        "color": NAVY,
        "art": "nukes",
        "head": "KIM ORDERS TACTICAL NUKES SPREAD WIDER",
        "sub": "Kim Jong Un tours nuclear-material sites and calls the "
               "North's nuclear status 'absolutely inviolable'.",
        "badge": "OFFICIAL",
    },
    {
        "banner": "2 KILLED  ·  4 HURT",
        "color": RED,
        "art": "drone",
        "head": "IRAN-BLAMED DRONE STRIKE KILLS 2 ITALIANS IN KUWAIT",
        "sub": "Technicians at an air-defence site die in debris from "
               "intercepted drones; Tehran denies any role.",
        "badge": "CONFIRMED",
    },
    {
        "banner": "65 MPH GUSTS",
        "color": TEAL,
        "art": "parade",
        "head": "MACY'S PARADE POSTPONED \u2014 FIRST TIME IN 100 YEARS",
        "sub": "A nor'easter battering the US East Coast pushes the 100th "
               "Thanksgiving parade to Saturday 28 November.",
        "badge": "CONFIRMED",
    },
]

TILES = [
    {"art": "mall", "head": "RUSSIAN MISSILES HIT KYIV MALL",
     "sub": "7 wounded; 113 drones overnight", "badge": "CONFIRMED",
     "color": (90, 60, 120)},
    {"art": "split", "head": "PYONGYANG HALTS ARMS TO MOSCOW",
     "sub": "KN-23 missiles paused, Kyiv intel says", "badge": "REPORTED",
     "color": (120, 40, 40)},
    {"art": "tariff", "head": "US PROPOSES TARIFFS ON 14 ECONOMIES",
     "sub": "China capped at 20%; hearing 25 Jan", "badge": "OFFICIAL",
     "color": (20, 80, 120)},
    {"art": "oil", "head": "HOUTHIS HIT SAUDI PORTS; OIL JUMPS",
     "sub": "Ras Tanura, Jeddah; Brent $90.80 +2.3%", "badge": "CONFIRMED",
     "color": (140, 90, 10)},
    {"art": "rocket", "head": "FIRST PAKISTANI ASTRONAUT REACHES TIANGONG",
     "sub": "Shenzhou-24; 90+ experiments planned", "badge": "OFFICIAL",
     "color": (10, 60, 110)},
    {"art": "gaza", "head": "ISRAELI STRIKES KILL 9 IN GAZA",
     "sub": "Incl. Hamas deputy education chief", "badge": "REPORTED",
     "color": (110, 60, 20)},
    {"art": "mine", "head": "GOLD MINE FLOOD KILLS 13 IN BOGOR",
     "sub": "13 more missing 100 m underground", "badge": "CONFIRMED",
     "color": (60, 80, 30)},
    {"art": "ukflag", "head": "UK NET MIGRATION 77,000 \u2014 LOWEST SINCE 1997",
     "sub": "Indians largest group in and out", "badge": "OFFICIAL",
     "color": (30, 60, 110)},
    {"art": "chart", "head": "NIKKEI \u22122.8% AS CHIP ROUT SWEEPS ASIA",
     "sub": "Shanghai \u22122.0%; Hang Seng \u22121.1%", "badge": "CONFIRMED",
     "color": (150, 30, 30)},
    {"art": "tennis", "head": "SINNER OUT OF AUSTRALIAN OPEN",
     "sub": "Knee surgery rules out January Slam", "badge": "OFFICIAL",
     "color": (20, 100, 60)},
]

# Index: the remaining 25 stories, one fact each.
INDEX = [
    ("EUROPE", (30, 60, 110), "Russia war dead \u2265490,334 \u2014 leaked data, BBC analysis"),
    ("EUROPE", (30, 60, 110), "NATO pledges space defence; 'Sputnik-S' nuke satellite feared in weeks"),
    ("EUROPE", (30, 60, 110), "Trump to Putin: 'pull back all military aggression' in Europe"),
    ("EUROPE", (30, 60, 110), "Germany arrests 2 Iraqis over synagogue attack plot"),
    ("EUROPE", (30, 60, 110), "Poland sets no-fly buffer along Ukraine border"),
    ("ASIA", (150, 30, 30), "Nvidia halts AI server shipments to 4 SE Asian states"),
    ("ASIA", (150, 30, 30), "Anthropic completes $81.3B IPO on Nasdaq \u2014 first AI-lab listing"),
    ("EUROPE", (30, 60, 110), "ECB picks Spain's Hernandez de Cos as next chief"),
    ("EUROPE", (30, 60, 110), "Diesel tanker capsizes off Ibiza; 1 dead, 7,000 t aboard"),
    ("ASIA", (150, 30, 30), "Bangkok refinery blast injures 9, three critically"),
    ("AFRICA", (200, 140, 20), "Cairo tanker-fire toll rises to 31, health ministry says"),
    ("MIDEAST", (140, 90, 10), "Tanker 'hit by mine' near Hormuz; IRGC claims 2 tankers struck"),
    ("N AMERICA", (20, 100, 60), "CIA unclassified system breached in cyberattack"),
    ("S AMERICA", (20, 100, 60), "Colombia police free ~30 hostages after 18-hour standoff"),
    ("AFRICA", (200, 140, 20), "Libya: 2 soldiers killed in Ukrainian strike on Russian ships"),
    ("MIDEAST", (140, 90, 10), "Israel edges to 5th election in 4 years as coalition talks stall"),
    ("EUROPE", (30, 60, 110), "Russia passes 2027\u201329 budget, biggest military spend since USSR"),
    ("ASIA", (150, 30, 30), "Mumbai marks 18th anniversary of 26/11 attacks"),
    ("N AMERICA", (20, 100, 60), "FAA ground stop at Miami after FedEx jet overruns runway"),
    ("N AMERICA", (20, 100, 60), "Shein to pay $129m to settle US shipping claims"),
    ("AFRICA", (200, 140, 20), "Cheaper twice-yearly HIV shots reach Africa"),
    ("ASIA", (150, 30, 30), "Saudi basketball beats China 82\u201380 in World Cup qualifier"),
    ("OCEANIA", (90, 60, 120), "Pant scores 54 off 21 in NZ club game under false name"),
    ("N AMERICA", (20, 100, 60), "US jobless claims fall 13,000 to 189,000; Q3 GDP revised up"),
    ("MARKETS", (176, 124, 0), "Bitcoin $60,219 +1.0% as dormant supply rises"),
]

UTC_STRIP = [
    ("02:00", "KYIV", "Russian barrage hits mall, 7 hurt"),
    ("06:30", "KUWAIT", "Drone debris kills 2 Italians"),
    ("09:30", "LONDON", "UK migration 77,000 released"),
    ("09:49", "KYIV", "GUR: N. Korea halts arms to Russia"),
    ("13:00", "FRANKFURT", "ECB names Hernandez de Cos"),
    ("16:00", "WASHINGTON", "US proposes tariffs on 14 economies"),
    ("22:00", "NEW YORK", "Nor'easter gusts hit 60 mph"),
]

NUMBERS = [
    ("$90.80", "BRENT CRUDE +2.3%"),
    ("\u22122.8%", "NIKKEI 225"),
    ("490,334", "RUSSIAN WAR DEAD"),
    ("77,000", "UK NET MIGRATION"),
    ("65 MPH", "PARADE GUSTS"),
    ("31", "KILLED \u00b7 CAIRO FIRE"),
]

# ---- flat illustrations ------------------------------------------------

def art_nukes(d, box):
    """Dark sky, warhead silhouettes and a radiation trefoil."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(24, 28, 48))
    d.ellipse([x1 - 78, y0 + 8, x1 - 8, y0 + 78], fill=(201, 162, 39))
    # ground line
    d.rectangle([x0, y1 - 26, x1, y1], fill=(16, 19, 34))
    # seven warhead silhouettes, rising left to right
    for i in range(7):
        wx = x0 + 14 + i * 42
        wh = 34 + (i % 3) * 12
        wy = y1 - 26 - wh
        d.polygon([(wx, wy + 14), (wx + 9, wy), (wx + 18, wy + 14),
                   (wx + 15, wy + wh), (wx + 3, wy + wh)], fill=(210, 210, 200))
        d.rectangle([wx + 6, wy + wh - 8, wx + 12, wy + wh + 4], fill=(178, 34, 34))
    # trefoil mark
    cx, cy = x0 + 52, y0 + 34
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], outline=(201, 162, 39), width=3)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(201, 162, 39))
    for ang in (90, 210, 330):
        import math
        a = math.radians(ang)
        px, py = cx + int(14 * math.cos(a)), cy - int(14 * math.sin(a))
        d.pieslice([px - 8, py - 8, px + 8, py + 8], start=ang - 40, end=ang + 40,
                   fill=(201, 162, 39))


def art_drone(d, box):
    """Dusk sky over a Gulf skyline, drone and blast burst."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(214, 138, 74))
    d.rectangle([x0, y0, x1, y0 + 34], fill=(232, 178, 120))
    d.ellipse([x1 - 66, y0 + 6, x1 - 16, y0 + 56], fill=(250, 220, 160))
    # skyline
    base = y1 - 18
    for i, (bw, bh) in enumerate([(26, 52), (18, 74), (30, 44), (16, 62), (24, 38)]):
        bx = x0 + 12 + i * 58
        d.rectangle([bx, base - bh, bx + bw, base], fill=(90, 52, 44))
        for wy in range(base - bh + 8, base - 6, 14):
            d.rectangle([bx + 4, wy, bx + bw - 4, wy + 6], fill=(250, 220, 160))
    d.rectangle([x0, base, x1, y1], fill=(70, 40, 36))
    # blast burst top-left
    cx, cy = x0 + 62, y0 + 30
    for r, col in ((26, (255, 200, 60)), (18, (255, 120, 30)), (10, (255, 240, 200))):
        pts = []
        import math
        for k in range(12):
            a = math.radians(k * 30)
            rr = r if k % 2 == 0 else r * 0.55
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(pts, fill=col)
    # drone silhouette
    dx, dy = x1 - 96, y0 + 78
    d.ellipse([dx - 22, dy - 4, dx + 22, dy + 4], fill=(30, 30, 30))
    d.rectangle([dx - 5, dy - 8, dx + 5, dy + 8], fill=(30, 30, 30))
    d.ellipse([dx - 30, dy - 8, dx - 12, dy - 2], outline=(30, 30, 30), width=2)
    d.ellipse([dx + 12, dy - 8, dx + 30, dy - 2], outline=(30, 30, 30), width=2)


def art_parade(d, box):
    """Storm sky, giant balloon over a Manhattan street."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(58, 84, 110))
    # wind swirls
    for i, wy in enumerate((y0 + 18, y0 + 46, y0 + 74)):
        d.arc([x0 + 10 + i * 30, wy, x0 + 90 + i * 30, wy + 26], start=200,
              end=20, fill=(200, 220, 235), width=3)
        d.line([x0 + 120 + i * 40, wy + 12, x0 + 210, wy + 12], fill=(200, 220, 235), width=2)
    # balloon: big red oval with face
    bx, by = x0 + 118, y0 + 26
    d.ellipse([bx, by, bx + 96, by + 78], fill=(178, 34, 34),
              outline=(120, 20, 20), width=3)
    d.ellipse([bx + 22, by + 26, bx + 36, by + 40], fill=(255, 255, 255))
    d.ellipse([bx + 60, by + 26, bx + 74, by + 40], fill=(255, 255, 255))
    d.ellipse([bx + 26, by + 30, bx + 32, by + 36], fill=(18, 22, 30))
    d.ellipse([bx + 64, by + 30, bx + 70, by + 36], fill=(18, 22, 30))
    d.arc([bx + 30, by + 44, bx + 66, by + 66], start=10, end=170,
          fill=(255, 255, 255), width=3)
    # street + buildings
    d.rectangle([x0, y1 - 30, x1, y1], fill=(40, 48, 60))
    d.rectangle([x0 + 6, y1 - 62, x0 + 40, y1 - 30], fill=(70, 80, 96))
    d.rectangle([x1 - 46, y1 - 70, x1 - 8, y1 - 30], fill=(70, 80, 96))
    for wy in range(y1 - 56, y1 - 32, 12):
        d.rectangle([x0 + 12, wy, x0 + 34, wy + 6], fill=(250, 220, 160))
        d.rectangle([x1 - 40, wy, x1 - 14, wy + 6], fill=(250, 220, 160))


def tile_art(d, box, kind, color):
    """Small flat motif for a tile, drawn inside `box`."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "mall":
        d.rectangle(box, fill=(232, 226, 214))
        d.rectangle([x0 + 14, y0 + 12, x1 - 14, y1 - 6], fill=color)
        d.rectangle([x0 + 22, y0 + 18, x1 - 22, y0 + 24], fill=(255, 255, 255))
        for i in range(4):
            d.rectangle([x0 + 22 + i * 36, y0 + 28, x0 + 46 + i * 36, y1 - 10],
                        fill=(255, 255, 255))
    elif kind == "split":
        d.rectangle(box, fill=(240, 232, 220))
        d.polygon([(x0, y1), (cx, y0), (x1, y1)], fill=color)
        d.line([cx, y0 + 6, cx, y1 - 6], fill=(255, 255, 255), width=4)
        d.ellipse([cx - 12, y0 + 8, cx + 12, y0 + 32], outline=(255, 255, 255), width=3)
    elif kind == "tariff":
        d.rectangle(box, fill=(226, 236, 244))
        f = SANS_B(30)
        d.text((x0 + 16, y0 + 4), "%", font=f, fill=color)
        d.line([x0 + 20, y1 - 8, x1 - 20, y0 + 10], fill=RED, width=4)
        d.text((x1 - 62, y1 - 26), "20%", font=SANS_B(16), fill=RED)
    elif kind == "oil":
        d.rectangle(box, fill=(250, 238, 214))
        d.ellipse([x0 + 18, y0 + 12, x0 + 58, y0 + 40], fill=(30, 30, 30))
        d.polygon([(cx - 2, y0 + 6), (cx + 26, y0 + 34), (cx - 2, y0 + 34)],
                  fill=(255, 140, 40))
        d.polygon([(cx - 24, y0 + 20), (cx + 2, y0 + 20), (cx - 24, y0 + 44)],
                  fill=(255, 200, 60))
        d.text((x1 - 78, y1 - 24), "+2.3%", font=SANS_B(15), fill=(34, 120, 60))
    elif kind == "rocket":
        d.rectangle(box, fill=(20, 33, 61))
        d.polygon([(cx - 10, y0 + 8), (cx + 10, y0 + 8), (cx + 6, y0 + 34),
                   (cx - 6, y0 + 34)], fill=(255, 255, 255))
        d.ellipse([cx - 10, y0 + 2, cx + 10, y0 + 16], fill=(178, 34, 34))
        d.polygon([(cx - 16, y0 + 28), (cx - 6, y0 + 32), (cx - 10, y0 + 42)],
                  fill=(178, 34, 34))
        d.polygon([(cx + 16, y0 + 28), (cx + 6, y0 + 32), (cx + 10, y0 + 42)],
                  fill=(178, 34, 34))
        d.polygon([(cx - 4, y0 + 34), (cx + 4, y0 + 34), (cx, y1 - 4)],
                  fill=(255, 200, 60))
        for sx, sy in ((x0 + 12, y0 + 10), (x1 - 16, y0 + 26), (x0 + 26, y1 - 12)):
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    elif kind == "gaza":
        d.rectangle(box, fill=(238, 228, 208))
        d.ellipse([x0 + 16, y0 + 8, x0 + 44, y0 + 36], fill=(201, 162, 39))
        d.rectangle([x0 + 14, y1 - 16, x1 - 14, y1 - 8], fill=(90, 90, 90))
        for i, bh in enumerate((22, 34, 26)):
            bx = x0 + 60 + i * 38
            d.rectangle([bx, y1 - 16 - bh, bx + 26, y1 - 16], fill=(120, 110, 100))
    elif kind == "mine":
        d.rectangle(box, fill=(226, 232, 210))
        d.polygon([(x0 + 12, y1 - 8), (cx, y0 + 6), (x1 - 12, y1 - 8)], fill=(90, 100, 60))
        d.ellipse([cx - 16, y0 + 14, cx + 16, y0 + 40], fill=(30, 60, 110))
        d.ellipse([cx - 16, y0 + 14, cx + 16, y0 + 28], fill=(120, 180, 220))
        d.line([x0 + 20, y1 - 10, x1 - 20, y1 - 10], fill=(60, 70, 40), width=3)
    elif kind == "ukflag":
        d.rectangle(box, fill=(30, 60, 110))
        d.line([x0, y0, x1, y1], fill=(255, 255, 255), width=6)
        d.line([x1, y0, x0, y1], fill=(255, 255, 255), width=6)
        d.line([cx, y0, cx, y1], fill=(255, 255, 255), width=12)
        d.line([x0, cy, x1, cy], fill=(255, 255, 255), width=12)
        d.line([cx, y0, cx, y1], fill=(178, 34, 34), width=6)
        d.line([x0, cy, x1, cy], fill=(178, 34, 34), width=6)
    elif kind == "chart":
        d.rectangle(box, fill=(255, 255, 255))
        d.line([x0 + 8, y1 - 10, x1 - 8, y1 - 10], fill=(180, 180, 180), width=2)
        d.line([x0 + 8, y0 + 6, x0 + 8, y1 - 10], fill=(180, 180, 180), width=2)
        pts = [(x0 + 14, y0 + 14), (x0 + 50, y0 + 20), (x0 + 86, y0 + 12),
               (x0 + 122, y0 + 26), (x0 + 158, y1 - 18)]
        d.line(pts, fill=RED, width=4, joint="curve")
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
        d.text((x1 - 58, y0 + 4), "\u22122.8%", font=SANS_B(14), fill=RED)
    elif kind == "tennis":
        d.rectangle(box, fill=(20, 100, 60))
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(200, 230, 60),
                  outline=(255, 255, 255), width=2)
        d.arc([cx - 20, cy - 20, cx + 20, cy + 20], start=300, end=60,
              fill=(255, 255, 255), width=2)
        d.arc([cx - 20, cy - 20, cx + 20, cy + 20], start=120, end=240,
              fill=(255, 255, 255), width=2)
        d.line([x0 + 8, y1 - 8, cx - 14, cy + 14], fill=(255, 255, 255), width=3)


# ---- world map ---------------------------------------------------------
# Stylised continents as polygons in a 330x190 map box.
CONTINENTS = [
    [(8, 30), (60, 18), (95, 22), (110, 35), (100, 55), (70, 70), (45, 75),
     (20, 60), (5, 45)],                                   # N America
    [(105, 8), (125, 5), (130, 18), (110, 20)],            # Greenland
    [(80, 95), (105, 90), (120, 105), (110, 140), (95, 155), (82, 130)],
                                                            # S America
    [(160, 25), (185, 20), (200, 30), (190, 50), (165, 48), (155, 38)],
                                                            # Europe
    [(160, 60), (195, 55), (215, 70), (205, 110), (185, 130), (168, 105),
     (158, 80)],                                           # Africa
    [(205, 20), (280, 15), (315, 30), (310, 60), (270, 75), (240, 70),
     (215, 50), (200, 35)],                                # Asia
    [(270, 80), (285, 78), (288, 88), (272, 90)],          # SE Asia islands
    [(275, 120), (305, 118), (310, 135), (285, 140), (272, 132)],
                                                            # Australia
]

PINS = [  # (x, y, label) in the same 330x190 box
    (292, 42, "PYONGYANG"), (188, 30, "KYIV"), (218, 60, "KUWAIT"),
    (55, 48, "NEW YORK"), (163, 28, "LONDON"), (283, 88, "BOGOR"),
    (198, 52, "GAZA"), (212, 62, "RIYADH"),
]


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(222, 234, 240))
    for poly in CONTINENTS:
        pts = [(x0 + px, y0 + py) for px, py in poly]
        d.polygon(pts, fill=(168, 190, 170), outline=(120, 145, 125))
    for px, py, label in PINS:
        x, y = x0 + px, y0 + py
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=RED, outline=(255, 255, 255), width=2)
    d.text((x0 + 6, y0 + 4), "WHERE IT HAPPENED", font=SANS_B(10), fill=NAVY)

# ---- composition -------------------------------------------------------

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 14                      # side margin
    cw = W - 2 * mx              # 996 content width

    # ---- masthead ------------------------------------------------------
    y = 10
    d.text((W // 2, y), "THURSDAY 26 NOVEMBER 2026", font=SERIF_B(42),
           fill=NAVY, anchor="ma")
    y = 62
    d.text((W // 2, y), "ONE DAY OF WORLD NEWS  \u00b7  ONE PICTURE",
           font=SANS_B(15), fill=INK, anchor="ma")
    y = 84
    d.text((W // 2, y), "38 STORIES  \u00b7  9 REGIONS  \u00b7  EVERY ONE FROM THIS THURSDAY",
           font=SANS_B(11), fill=(90, 90, 90), anchor="ma")
    y = 104
    d.line([mx, y, W - mx, y], fill=INK, width=2)
    d.line([mx, y + 4, W - mx, y + 4], fill=RULE, width=1)

    # ---- THE DAY IN UTC ------------------------------------------------
    y = 112
    uh = 62
    d.rectangle([mx, y, W - mx, y + uh], fill=NAVY)
    d.text((mx + 10, y + 6), "THE DAY IN UTC", font=SANS_B(11), fill=GOLD)
    colw = (cw - 150) / 7
    for i, (t, place, ev) in enumerate(UTC_STRIP):
        cx = mx + 150 + i * colw
        d.text((cx, y + 5), t, font=MONO_B(12), fill=(255, 255, 255))
        d.text((cx, y + 21), place, font=SANS_B(9), fill=GOLD)
        draw_wrapped(d, (cx, y + 33), ev, SANS(8), colw - 8,
                     (225, 225, 225), leading=10, max_lines=2)
    y += uh + 6

    # ---- THE DAY IN NUMBERS --------------------------------------------
    nh = 46
    d.rectangle([mx, y, W - mx, y + nh], fill=SOFT, outline=RULE)
    d.text((mx + 10, y + 6), "THE DAY IN NUMBERS", font=SANS_B(11), fill=NAVY)
    colw = (cw - 170) / 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = mx + 170 + i * colw
        d.text((cx, y + 4), num, font=SANS_B(17), fill=RED)
        d.text((cx, y + 25), label, font=SANS_B(8), fill=INK)
    y += nh + 8

    # ---- 3 leads ---------------------------------------------------------
    lw = (cw - 2 * 9) // 3       # 326
    lh = 232
    lead_art = {"nukes": art_nukes, "drone": art_drone, "parade": art_parade}
    for i, lead in enumerate(LEADS):
        x = mx + i * (lw + 9)
        d.rectangle([x, y, x + lw, y + lh], outline=RULE, width=1, fill=(255, 255, 255))
        # number banner on top
        d.rectangle([x, y, x + lw, y + 30], fill=lead["color"])
        d.text((x + 10, y + 7), lead["banner"], font=SANS_B(13), fill=(255, 255, 255))
        badge(d, x + lw - 82, y + 8, lead["badge"])
        # illustration
        lead_art[lead["art"]](d, (x + 1, y + 31, x + lw - 1, y + 31 + 104))
        # headline + sub
        ty = y + 31 + 104 + 6
        ty = draw_wrapped(d, (x + 8, ty), lead["head"], SANS_B(14), lw - 16,
                          INK, leading=17, max_lines=2)
        draw_wrapped(d, (x + 8, ty + 2), lead["sub"], SANS(10), lw - 16,
                     (70, 70, 70), leading=13, max_lines=2)
    y += lh + 8

    # ---- 10 small tiles --------------------------------------------------
    tw = (cw - 4 * 8) // 5       # 193
    th = 110
    for row in range(2):
        for col in range(5):
            t = TILES[row * 5 + col]
            x = mx + col * (tw + 8)
            ty0 = y + row * (th + 8)
            d.rectangle([x, ty0, x + tw, ty0 + th], outline=RULE, width=1,
                        fill=(255, 255, 255))
            tile_art(d, (x + 1, ty0 + 1, x + tw - 1, ty0 + 47), t["art"], t["color"])
            hy = draw_wrapped(d, (x + 6, ty0 + 52), t["head"], SANS_B(10), tw - 12,
                              INK, leading=12, max_lines=2)
            draw_wrapped(d, (x + 6, hy), t["sub"], SANS(9), tw - 12,
                         (80, 80, 80), leading=11, max_lines=2)
            badge(d, x + tw - 74, ty0 + th - 18, t["badge"])
    y += 2 * th + 8 + 8

    # ---- bottom band: map + index + date check ---------------------------
    by = y
    bh = H - by - 26             # leaves room for the footer line
    # left column: map on top, date check below
    map_w = 330
    map_h = 196
    d.rectangle([mx, by, mx + map_w, by + map_h], outline=RULE, width=1)
    draw_map(d, (mx + 1, by + 1, mx + map_w - 1, by + map_h - 1))
    dcy = by + map_h + 8
    dch = by + bh - dcy
    d.rectangle([mx, dcy, mx + map_w, dcy + dch], fill=NAVY, outline=RULE)
    d.text((mx + 10, dcy + 8), "DATE CHECK", font=SANS_B(12), fill=GOLD)
    dc_lines = [
        "IN: only events that happened or were first reported on Thu 26 Nov 2026, any time zone.",
        "OUT: 25 Nov events (Shenzhou-24 launch; Kim's tour was reported 26 Nov, so it counts).",
        "NOT YET: Macy's parade (Sat 28 Nov); OPEC+ decision (weekend); ECB handover (2027).",
        "SOURCES: Reuters, AP, BBC, Al Jazeera, Euronews, DW, FT, KCNA, ONS, WSJ.",
    ]
    yy = draw_wrapped(d, (mx + 10, dcy + 30), " ".join(dc_lines), SANS(9),
                      map_w - 20, (235, 235, 235), leading=13)

    # right column: dense 3-column index
    ix = mx + map_w + 12
    iw = W - mx - ix
    d.text((ix, by), "THE REST OF THE DAY \u2014 25 MORE STORIES",
           font=SANS_B(12), fill=NAVY)
    d.line([ix, by + 18, W - mx, by + 18], fill=INK, width=1)
    colw = iw / 3
    rows = [INDEX[i::3] for i in range(3)]   # 9 / 8 / 8
    item_h = (bh - 26) / 9
    for ci, col_items in enumerate(rows):
        cx = ix + ci * colw
        for ri, (region, color, text) in enumerate(col_items):
            iy = by + 24 + ri * item_h
            region_dot(d, cx + 4, iy + 5, color)
            draw_wrapped(d, (cx + 12, iy), text, SANS(9), colw - 16,
                         INK, leading=11, max_lines=2)

    # ---- footer ----------------------------------------------------------
    fy = H - 18
    d.line([mx, fy - 4, W - mx, fy - 4], fill=RULE, width=1)
    d.text((mx, fy), "38 stories \u00b7 9 regions \u00b7 every one from Thursday 26 November 2026",
           font=SANS(9), fill=(110, 110, 110))
    d.text((W - mx, fy), "news-image-20261126 \u00b7 mrizki158",
           font=SANS(9), fill=(110, 110, 110), anchor="ra")

    img.save(OUT, format="PNG", optimize=True)
    return OUT


if __name__ == "__main__":
    path = build()
    size = os.path.getsize(path)
    print(f"wrote {path} ({size} bytes)")
