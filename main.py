"""News-image entry for make.fun's "Sum up 27 November's world news in one image".

Draws a 1024x1024 broadsheet PNG with PIL: masthead, lead banner, KPI
strip, 40 dated stories in 10 regions, 4 drawn scenes, a schematic
numbered world map, a UTC daypart timeline and a date check.
Fully deterministic, no network, no timestamps. Writes to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 242, 231)      # newsprint
INK = (26, 26, 26)
RED = (179, 32, 44)
BLUE = (31, 68, 110)
GREY = (110, 104, 92)
LIGHT = (232, 224, 205)
GOLD = (176, 132, 40)

FONT_PATHS = {
    "serif_b": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    ],
    "sans": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ],
    "sans_b": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
}


def font(kind, size):
    for path in FONT_PATHS[kind]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# --- content: 40 stories, first reported on Friday 27 November 2026 ---
# (tag "2 SRC" = corroborated by 2+ outlets in our research)
REGIONS = [
    ("MIDDLE EAST", [
        ("Drone attack on Kuwait base kills two Italian technicians", True),
        ("Iran: tankers and LNG carrier hit mines in Strait of Hormuz", True),
        ("Houthis target Saudi ports and Riyadh with missiles", False),
        ("Hamas weighs response to escalating Israeli strikes", False),
    ]),
    ("EUROPE", [
        ("EU summit ends early; \u20ac45bn Ukraine loan pushed to December", False),
        ("European leaders choose De Cos as next ECB president", False),
        ("Trump urges Putin to end aggression across Europe", False),
        ("UK net migration falls to 77,000, lowest since 1997", False),
    ]),
    ("NORTH AMERICA", [
        ("US proposes tariffs on 14 partners; allies reject the case", True),
        ("US force-posture review for Europe delayed past 1 December", False),
        ("Judge blocks Trump's birthright citizenship rules", False),
        ("Macy's 100th Thanksgiving parade postponed by severe winds", False),
    ]),
    ("CHINA & EAST ASIA", [
        ("Beijing pledges bigger state role to steady stock markets", False),
        ("China tests floating bridge of boats for Taiwan landings", False),
        ("North Korea reportedly halts missile aid to Russia", False),
        ("N. Korean troops crossed border 40+ times in Oct\u2013Nov", False),
    ]),
    ("ASIA-PACIFIC", [
        ("NZ coalition one seat short of a majority: 65 of 130", True),
        ("Bangladesh garment workers clash with police over wages", False),
        ("Ex-aide to Sheikh Hasina detained amid Bangladesh tensions", False),
        ("Guangzhou launches lithium hydroxide futures; price sinks", False),
    ]),
    ("AFRICA", [
        ("Congo Ebola cases pass 12,000 as fighting disrupts aid", True),
        ("Guinea-Bissau rulers postpone elections to November 2028", False),
        ("Kenya: ex-governor Obado jailed 25 years for murder", False),
        ("Cameroon 'spent $438m outside budget rules' in 2025", False),
    ]),
    ("MARKETS & TRADE", [
        ("Brent settles at $96.57, up about 8% in three sessions", True),
        ("UN forecasts zero growth in global maritime trade in 2026", False),
        ("Markets drop as tariff shock cools the AI rally", False),
        ("Bitcoin's dormant supply rises near $60,000", False),
    ]),
    ("TECHNOLOGY", [
        ("Nvidia halts Southeast Asia chip shipments in US crackdown", False),
        ("Nvidia suppliers warned not to serve Chinese clients", False),
        ("Drone sets world speed record: 727 km/h in Germany", False),
        ("AFP platform knocked out by a cyberattack", False),
    ]),
    ("HEALTH & DISASTERS", [
        ("Egypt fire death toll rises to 31; driver detained", False),
        ("Fuel ship capsizes off Ibiza; one crew member dies", False),
        ("Sanofi agrees a buyout in the day's pharma dealing", False),
        ("Estonia scrambles jets and drones amid drone threats", False),
    ]),
    ("SPORT, VOTES & COURTS", [
        ("Morocco reach U-17 World Cup knockouts despite Spain loss", False),
        ("Senegal reach U-17 World Cup knockout stage", False),
        ("Spain heads to snap polls on 29 Nov; Vox eyes power", False),
        ("Canada court weighs Quebec's Bill 21 symbols ban", False),
    ]),
]

KPI = [
    ("BRENT $96.57", "up ~8% in 3 sessions", "drop"),
    ("EBOLA 12,000+", "cases in Congo", "virus"),
    ("NZ 65 / 130", "coalition one seat short", "ballot"),
    ("UK MIGRATION 77K", "lowest since 1997", "down"),
]

# schematic continents, (lon, lat) polygons
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 62), (-60, 55), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
     (-90, 21), (-97, 16), (-105, 20), (-117, 33), (-125, 40), (-124, 48),
     (-135, 60), (-155, 58)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
     (-50, -30), (-58, -35), (-65, -45), (-70, -55), (-75, -40), (-80, -20)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (32, -29),
     (20, -35), (15, -27), (12, -18), (9, 4), (-8, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 58), (8, 57), (12, 55),
     (18, 56), (21, 60), (25, 65), (30, 70), (40, 68), (45, 60), (40, 50),
     (35, 45), (28, 41), (23, 36), (19, 40), (12, 44), (8, 44), (3, 42),
     (-2, 37)],
    [(40, 68), (50, 70), (60, 70), (70, 72), (80, 73), (90, 75), (100, 77),
     (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 66),
     (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (150, 60),
     (142, 50), (140, 40), (135, 35), (130, 32), (127, 35), (122, 38),
     (120, 30), (115, 22), (110, 20), (105, 10), (100, 8), (95, 15),
     (90, 22), (85, 20), (80, 15), (75, 8), (72, 20), (66, 25), (60, 25),
     (55, 26), (50, 29), (48, 30), (44, 29), (40, 36), (40, 45), (35, 42),
     (30, 41), (28, 41), (30, 45), (35, 48), (40, 55)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -27), (150, -22),
     (146, -19), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
     (126, -14), (122, -17), (118, -20)],
]
# (lon, lat, label) map dots, numbered in story order of appearance
DOTS = [
    (47.5, 29.3, "1"),    # Kuwait City
    (30.5, 50.4, "7"),    # Kyiv
    (-0.1, 51.5, "8"),    # London
    (-74.0, 40.7, "11"),  # New York
    (174.8, -41.3, "17"), # Wellington
    (15.3, -4.3, "21"),   # Kinshasa
]

TIMELINE = [
    ("OVERNIGHT", "Houthis hit Saudi ports and Riyadh"),
    ("MORNING", "EU summit ends early; \u20ac45bn loan deferred"),
    ("MIDDAY", "US proposes tariffs on 14 partners"),
    ("AFTERNOON", "Trump urges Putin to pull back"),
    ("EVENING", "Brent settles at $96.57"),
]


def draw_icon(d, kind, x, y):
    if kind == "drop":
        d.polygon([(x + 10, y), (x + 18, y + 12), (x + 2, y + 12)], fill=BLUE)
        d.ellipse([x + 1, y + 10, x + 19, y + 20], fill=BLUE)
    elif kind == "virus":
        d.ellipse([x + 4, y + 4, x + 16, y + 16], fill=RED)
        for dx, dy in [(10, 0), (10, 20), (0, 10), (20, 10)]:
            d.line([x + 10, y + 10, x + dx, y + dy], fill=RED, width=2)
    elif kind == "ballot":
        d.rectangle([x + 2, y + 8, x + 18, y + 19], outline=INK, width=2)
        d.line([x + 8, y + 8, x + 12, y + 2, x + 16, y + 6], fill=RED, width=2)
    elif kind == "down":
        d.line([x + 2, y + 3, x + 8, y + 10, x + 13, y + 6, x + 18, y + 15],
               fill=RED, width=2)
        d.polygon([(x + 18, y + 15), (x + 13, y + 15), (x + 18, y + 10)], fill=RED)


def draw_scene(d, kind, x, y, w, h):
    """Small schematic drawn scene inside a panel."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=GREY)
    if kind == "kuwait":
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(226, 203, 150))
        d.arc([x + 18, y + 18, x + 58, y + 58], 200, 340, fill=INK, width=2)
        d.line([x + 38, y + 38, x + 38, y + h - 26], fill=INK, width=2)
        d.line([x + 38, y + 38, x + 58, y + 22], fill=INK, width=2)
        d.ellipse([x + 150, y + 16, x + 178, y + 26], fill=INK)
        d.line([x + 150, y + 21, x + 140, y + 16], fill=INK, width=2)
        d.line([x + 178, y + 21, x + 188, y + 16], fill=INK, width=2)
        for dx, dy in [(0, 0), (10, 6), (-8, 8), (6, -8)]:
            d.line([x + 205 + dx, y + 52 + dy, x + 215 + dx, y + 62 + dy],
                   fill=RED, width=2)
    elif kind == "hormuz":
        d.rectangle([x, y + h - 34, x + w, y + h], fill=(52, 96, 140))
        d.polygon([(x + 20, y + h - 52), (x + 200, y + h - 52),
                   (x + 190, y + h - 34), (x + 30, y + h - 34)], fill=INK)
        for cx in (60, 110, 160):
            d.rectangle([x + cx, y + h - 66, x + cx + 26, y + h - 52],
                        fill=RED)
        d.ellipse([x + 196, y + 22, x + 212, y + 38], fill=INK)
        for ang in range(0, 360, 45):
            import math
            r1, r2 = 10, 15
            a = math.radians(ang)
            d.line([x + 204 + r1 * math.cos(a), y + 30 + r1 * math.sin(a),
                    x + 204 + r2 * math.cos(a), y + 30 + r2 * math.sin(a)],
                   fill=INK, width=2)
    elif kind == "ballot":
        d.rectangle([x + 70, y + 44, x + 170, y + h - 18], fill=BLUE)
        d.rectangle([x + 100, y + 38, x + 140, y + 46], fill=INK)
        d.polygon([(x + 96, y + 12), (x + 144, y + 12), (x + 138, y + 38),
                   (x + 102, y + 38)], fill=(255, 255, 255), outline=INK)
        d.text((x + 108, y + 20), "65/130", font=font("sans_b", 13), fill=RED)
    elif kind == "parade":
        d.ellipse([x + 70, y + 14, x + 170, y + 62], fill=(214, 90, 60))
        d.ellipse([x + 95, y + 30, x + 115, y + 46], fill=(255, 255, 255))
        d.ellipse([x + 125, y + 30, x + 145, y + 46], fill=(255, 255, 255))
        for sx in (90, 120, 150):
            d.line([x + sx, y + 62, x + sx - 8, y + h - 14], fill=GREY, width=1)
        for wy in (26, 44, 62):
            d.line([x + 12, y + wy, x + 52, y + wy + 8], fill=BLUE, width=2)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f_title = font("serif_b", 52)
    f_sub = font("sans_b", 15)
    f_lead = font("sans_b", 18)
    f_kpi_v = font("sans_b", 21)
    f_kpi_l = font("sans", 12)
    f_reg = font("sans_b", 14)
    f_story = font("sans", 13)
    f_small = font("sans", 11)
    f_small_b = font("sans_b", 11)
    f_cap = font("sans", 12)

    # masthead
    d.text((W // 2, 14), "THE WORLD IN ONE DAY", font=f_title,
           fill=INK, anchor="ma")
    d.text((W // 2, 72), "FRIDAY 27 NOVEMBER 2026  ·  40 DATED STORIES  ·  10 REGIONS",
           font=f_sub, fill=RED, anchor="ma")
    d.line([16, 94, W - 16, 94], fill=INK, width=2)

    # lead banner
    d.rectangle([16, 100, W - 16, 140], fill=RED)
    lead = ("LEAD \u2014 KUWAIT: Drone attack kills two Italian technicians; "
            "Italy blames Iranian drones.")
    d.text((28, 112), lead, font=f_lead, fill=(255, 255, 255))

    # KPI strip
    y0, bh = 148, 46
    for i, (val, lab, icon) in enumerate(KPI):
        x = 16 + i * 248
        d.rectangle([x, y0, x + 240, y0 + bh], fill=(255, 255, 255),
                    outline=GREY)
        draw_icon(d, icon, x + 10, y0 + 13)
        d.text((x + 38, y0 + 5), val, font=f_kpi_v, fill=INK)
        d.text((x + 38, y0 + 28), lab, font=f_kpi_l, fill=GREY)

    # story columns: 5 regions each
    n = 1
    for col, regions in enumerate((REGIONS[:5], REGIONS[5:])):
        x = 16 + col * 504
        y = 208
        for name, stories in regions:
            d.text((x, y), name, font=f_reg, fill=BLUE)
            d.line([x, y + 19, x + 472, y + 19], fill=BLUE, width=1)
            y += 21
            for text, two_src in stories:
                num = f"{n:02d} "
                max_w = 472 - 34 - (40 if two_src else 0)
                lines = wrap(d, text, f_story, max_w)
                d.text((x, y), num, font=f_small_b, fill=RED)
                ty = y
                for ln in lines[:2]:
                    d.text((x + 26, ty), ln, font=f_story, fill=INK)
                    ty += 15
                if two_src:
                    d.text((x + 472, y), "2 SRC", font=f_small_b,
                           fill=GOLD, anchor="ra")
                y += 15 * max(1, min(2, len(lines))) + 1
                n += 1
            y += 3

    # drawn scenes strip
    sy = 668
    d.text((16, sy), "DRAWN SCENES", font=f_reg, fill=BLUE)
    d.line([16, sy + 19, W - 16, sy + 19], fill=BLUE, width=1)
    scenes = [
        ("kuwait", "1 \u00b7 KUWAIT \u2014 radar base under attack"),
        ("hormuz", "2 \u00b7 HORMUZ \u2014 tanker, mine in the strait"),
        ("ballot", "17 \u00b7 WELLINGTON \u2014 65 of 130 seats"),
        ("parade", "12 \u00b7 NEW YORK \u2014 the 100th parade waits"),
    ]
    for i, (kind, cap) in enumerate(scenes):
        x = 16 + i * 248
        draw_scene(d, kind, x, sy + 26, 240, 96)
        d.text((x, sy + 128), cap, font=f_cap, fill=INK)

    # bottom band: map + timeline
    by = 824
    d.line([16, by, W - 16, by], fill=INK, width=2)
    d.text((16, by + 8), "NUMBERED MAP \u2014 SCHEMATIC, NOT TO SCALE",
           font=f_reg, fill=BLUE)
    mx, my, mw, mh = 16, by + 32, 520, 128
    d.rectangle([mx, my, mx + mw, my + mh], fill=(224, 236, 242),
                outline=GREY)
    for poly in CONTINENTS:
        pts = [(mx + (lon + 170) / 350 * mw,
                my + (75 - lat) / 130 * mh) for lon, lat in poly]
        d.polygon(pts, fill=(216, 205, 180), outline=(150, 140, 120))
    for lon, lat, lab in DOTS:
        px = mx + (lon + 170) / 350 * mw
        py = my + (75 - lat) / 130 * mh
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED)
        d.text((px, py - 1), lab, font=font("sans_b", 10),
               fill=(255, 255, 255), anchor="mm")

    tx = 560
    d.text((tx, by + 8), "THE DAY IN ORDER \u2014 UTC DAYPARTS",
           font=f_reg, fill=BLUE)
    ty = by + 34
    for part, text in TIMELINE:
        d.text((tx, ty), part, font=f_small_b, fill=RED)
        d.text((tx + 96, ty), text, font=f_story, fill=INK)
        ty += 22
    d.text((tx, ty + 2), "HOW SURE: 2 SRC = corroborated by 2+ outlets",
           font=f_small, fill=GREY)

    # footer: date check + sources
    d.line([16, 988, W - 16, 988], fill=INK, width=1)
    d.text((16, 994), "DATE CHECK \u2014 All 40 stories happened or were first "
           "reported on Friday 27 November 2026.",
           font=f_small_b, fill=INK)
    d.text((W - 16, 994), "Sources: 10things.news \u00b7 micro.mu \u00b7 "
           "standardtopic \u00b7 clisa.ai \u00b7 ncircular.org \u00b7 investsolutions.eu",
           font=f_small, fill=GREY, anchor="ra")

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(outdir, exist_ok=True)
        path = os.path.join(outdir, "entry.png")
        img.save(path, "PNG")
    except OSError:
        path = "entry.png"
        img.save(path, "PNG")
    print("wrote", path, img.size)


if __name__ == "__main__":
    main()
