#!/usr/bin/env python3
"""Fresh poster generator for news-image-20261128.

Builds a 1024x1024 broadsheet of Saturday 28 November 2026 world news:
34 verified stories, 10 regions, 12 fields. All facts come from RESEARCH.md
in this directory. Run: python3 gen_poster.py  ->  entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

CREAM = (250, 245, 233)
PAPER = (252, 249, 240)
INK = (22, 22, 22)
RED = (176, 32, 32)
DARKRED = (140, 20, 20)
GREY = (90, 88, 82)
LIGHTGREY = (200, 196, 186)
NAVY = (26, 42, 74)
GOLD = (176, 132, 20)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


REGION_COLORS = {
    "Europe": (36, 86, 166),
    "Middle East": (176, 58, 46),
    "East Asia": (125, 60, 152),
    "SE Asia": (20, 143, 119),
    "South Asia": (183, 149, 11),
    "Africa": (30, 132, 73),
    "N. America": (46, 134, 193),
    "Latin Am.": (202, 111, 30),
    "Oceania": (93, 109, 126),
    "Global": (66, 73, 73),
}

REGION_COUNTS = [
    ("Europe", 9), ("N. America", 7), ("Latin Am.", 5), ("Middle East", 4),
    ("East Asia", 3), ("Global", 2), ("SE Asia", 1), ("South Asia", 1),
    ("Africa", 1), ("Oceania", 1),
]

# (number, place, region, topic, chip, headline, detail, why-or-None, scene)
HEROES = [
    (1, "TAIPEI, TAIWAN", "East Asia", "POLITICS", "OFFICIAL",
     "Taiwan votes nuclear back in; KMT holds Taipei",
     "KMT takes 11 of 22 posts, DPP 10; Chiang Wan-an re-elected. "
     "Referendum passes: 7.43m yes, 4.56m no.",
     "Decides Taiwan's energy future.",
     "ballot"),
    (2, "GULF OF OMAN", "Middle East", "CONFLICT", "CONFIRMED",
     "US disables ship it says breached Iran blockade",
     "US forces fired on the Palau-flagged Pacific Archer; it lost "
     "propulsion. Iran's rial hit a record low.",
     "Blockade squeezes Iran's oil trade.",
     "ship"),
    (3, "KUNAR, AFGHANISTAN", "South Asia", "DISASTER", "CONFIRMED",
     "School blast kills 10 students, wounds 110",
     "Blast beside a school in Asadabad, Kunar. Most of the wounded "
     "are children.",
     "One of the deadliest school blasts.",
     "school"),
]

MEDIUM = [
    (4, "KYIV, UKRAINE", "Europe", "CONFLICT", "CLAIM",
     "Russia says it downed 1,246 drones; 9 killed",
     "Moscow claims a near-record overnight shoot-down. Seven died in Nizhyn.",
     "drones"),
    (5, "LOS ANGELES", "N. America", "DISASTER", "OFFICIAL",
     "M5.0 quake rattles coast, biggest since 2014",
     "USGS: 6 km off Manhattan Beach, 17:30 UTC. No major damage; LAX windows broke.",
     "quake"),
    (6, "JERUSALEM", "Middle East", "POLITICS", "REPORTED",
     "Netanyahu offers Eisenkot first turn as PM",
     "Caretaker PM would let his rival lead a unity government first. Talks Sunday.",
     "dome"),
    (7, "VICTORIA, AUSTRALIA", "Oceania", "POLITICS", "CONFIRMED",
     "Labor loses Victoria after 12 years",
     "Coalition wins a majority; Jess Wilson to be the state's first elected woman premier.",
     "vote"),
    (8, "NEW YORK", "N. America", "CULTURE", "CONFIRMED",
     "Macy's 100th parade, two days late",
     "Storm-postponed parade steps off at 08:30 ET: 100 balloons, 1,000 clowns.",
     "balloon"),
    (9, "MYANMAR", "SE Asia", "CONFLICT", "REPORTED",
     "Airstrikes kill dozens, incl. 20 at a wedding",
     "Witnesses say a wedding venue and a market were hit. The military is silent.",
     "flames"),
    (10, "MADRID", "Europe", "POLITICS", "REPORTED",
     "Spain votes Sunday; right leads polls",
     "Popular Party and Vox could oust Sanchez. Vox may enter government for the first time.",
     "vote"),
    (11, "UNITED STATES", "N. America", "ECONOMY", "OFFICIAL",
     "Black Friday online spend: record $13.1bn",
     "Adobe: up 11% on last year, topping forecasts, as AI tools steer shoppers.",
     "cart"),
]

ALSO_ON = [
    (12, "GAZA CITY", "Middle East", "Israeli strike kills 2 MSF guards at clinic"),
    (13, "RIYADH", "Middle East", "Houthis and Saudis trade missile attacks"),
    (14, "KYIV", "Europe", "Zelensky calls Trump-Putin friendship \u201cstrange\u201d"),
    (15, "BRUSSELS", "Europe", "EU leaders fail to agree 2028\u201334 budget"),
    (16, "FRANCE", "Europe", "44,500 march nationwide; 7 police hurt in Biarritz"),
    (17, "TIRANA", "Europe", "Student protests turn violent; 30+ hurt"),
    (18, "CANARY IS.", "Europe", "14 found dead on a migrant boat"),
    (19, "FALKLANDS", "Latin Am.", "Tribunal rejects Argentina bid to halt drilling, 18\u20133"),
    (20, "LONDON", "Europe", "Pensions dept confirms cyber-attack"),
    (21, "WASHINGTON", "N. America", "Hackers got into Air Force cloud platform"),
    (22, "USA", "N. America", "United Fidelity Bank seized, biggest since 2024"),
    (23, "USA", "N. America", "World Liberty token falls ~50% overnight"),
    (24, "VRAEM, PERU", "Latin Am.", "8 soldiers killed in helicopter crash"),
    (25, "PERU & ECUADOR", "Latin Am.", "El Ni\u00f1o floods; 34 dead in Ecuador"),
    (26, "ENTEBBE, UGANDA", "Africa", "Africa's first mRNA Ebola vaccine trial"),
    (27, "GLOBAL", "Global", "8 nations urge PA elections by early 2027"),
    (28, "MEXICO CITY", "Latin Am.", "Costa Rica bars UN rapporteur Albanese"),
    (29, "BRENTFORD", "Europe", "Brentford thrash Manchester United 4\u20130"),
    (30, "TOKYO", "East Asia", "Malinin sets short-program world record, 114.81"),
    (31, "S\u00c3O PAULO", "Latin Am.", "Palmeiras win fourth Copa Libertadores, 1\u20130"),
    (32, "SAN FRANCISCO", "N. America", "OpenAI countersues Apple over trade secrets"),
    (33, "PYONGYANG", "East Asia", "N. Korea hackers blamed for $6.3bn theft"),
    (34, "LONDON", "Europe", "Wales beat Japan 40\u201310 at Twickenham"),
]

NUMBERS = [
    ("1,246", "drones Russia says\nit downed overnight"),
    ("7.43m", "yes votes in Taiwan's\nnuclear referendum"),
    ("$13.1bn", "record US Black Friday\nonline spend"),
    ("10", "students killed in the\nKunar school blast"),
    ("5.0", "magnitude of the\nLos Angeles quake"),
    ("44,500", "people marching\nacross France"),
]

TIMELINE = [
    ("08:00", "Taiwan polls close;\ncounting begins"),
    ("13:30", "Macy's 100th parade\nsteps off in New York"),
    ("16:20", "Taiwan count done:\nnuclear vote passes"),
    ("17:00", "France: 44,500 march\nnationwide"),
    ("17:30", "M5.0 quake strikes\noff Los Angeles"),
    ("19:20", "Brentford 4\u20130\nManchester United"),
]

# lon/lat of pins 1..11 on the map
PINS = {
    1: (121, 23.5), 2: (58, 24), 3: (71, 35), 4: (32, 49.5),
    5: (-118, 34), 6: (35.2, 31.8), 7: (145, -37.8), 8: (-74, 40.7),
    9: (96, 21), 10: (-3.7, 40.4), 11: (-98, 39),
}
PIN_REGION = {
    1: "East Asia", 2: "Middle East", 3: "South Asia", 4: "Europe",
    5: "N. America", 6: "Middle East", 7: "Oceania", 8: "N. America",
    9: "SE Asia", 10: "Europe", 11: "N. America",
}


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_scene(d, kind, x, y, w, h, region):
    """Simple flat vector scene in a band (x, y, w, h)."""
    col = REGION_COLORS[region]
    sky = (233, 228, 214)
    d.rectangle([x, y, x + w, y + h], fill=sky)
    if kind == "ballot":
        # ballot box + paper + Taipei 101 silhouette
        d.rectangle([x + w - 52, y + 8, x + w - 34, y + h - 6], fill=(70, 70, 70))
        d.rectangle([x + w - 50, y + 14, x + w - 36, y + h - 10], fill=(120, 120, 120))
        d.rectangle([x + 14, y + h - 26, x + 66, y + h - 6], fill=col)
        d.rectangle([x + 22, y + h - 34, x + 58, y + h - 26], fill=(40, 40, 40))
        d.rectangle([x + 36, y + h - 52, x + 44, y + h - 34], fill=(250, 250, 250),
                    outline=col, width=2)
        d.ellipse([x + 76, y + 6, x + 96, y + 26], fill=(240, 180, 60))
    elif kind == "ship":
        d.rectangle([x, y + h - 16, x + w, y + h], fill=(90, 140, 180))
        d.polygon([(x + 12, y + h - 18), (x + 30, y + h - 18), (x + 26, y + h - 34),
                   (x + 16, y + h - 34)], fill=(60, 60, 60))
        d.rectangle([x + 34, y + h - 30, x + 88, y + h - 16], fill=col)
        d.rectangle([x + 40, y + h - 40, x + 60, y + h - 30], fill=(40, 40, 40))
        d.ellipse([x + w - 34, y + 6, x + w - 14, y + 26], fill=(240, 180, 60))
        for wx in (x + 8, x + 30, x + 52):
            d.arc([wx, y + h - 10, wx + 22, y + h + 2], 180, 360, fill=(255, 255, 255), width=2)
    elif kind == "school":
        d.polygon([(x, y + h), (x + 22, y + 8), (x + 52, y + 8), (x + 74, y + h)],
                  fill=(150, 160, 170))
        d.rectangle([x + 16, y + h - 30, x + 58, y + h - 6], fill=(200, 170, 120))
        d.polygon([(x + 10, y + h - 28), (x + 37, y + h - 46), (x + 64, y + h - 28)],
                  fill=col)
        d.rectangle([x + 32, y + h - 18, x + 42, y + h - 6], fill=(60, 50, 40))
        d.ellipse([x + w - 30, y + 6, x + w - 12, y + 24], fill=(240, 180, 60))
    elif kind == "drones":
        d.ellipse([x + w - 34, y + 6, x + w - 14, y + 26], fill=(240, 180, 60))
        for cx, cy in ((x + 26, y + 22), (x + 52, y + 14), (x + 78, y + 26)):
            d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(40, 40, 40))
            d.line([cx - 11, cy, cx + 11, cy], fill=(40, 40, 40), width=2)
            d.line([cx, cy - 11, cx, cy + 11], fill=(40, 40, 40), width=2)
        d.line([x + 10, y + h - 8, x + w - 10, y + h - 8], fill=col, width=3)
    elif kind == "quake":
        for i, amp in enumerate((6, 12, 20, 12, 6)):
            xx = x + 14 + i * 16
            d.line([xx, y + h // 2, xx + 8, y + h // 2 - amp], fill=col, width=3)
            d.line([xx + 8, y + h // 2 - amp, xx + 16, y + h // 2], fill=col, width=3)
        d.polygon([(x + w - 40, y + h - 6), (x + w - 28, y + 10), (x + w - 16, y + h - 6)],
                  fill=(120, 120, 120))
    elif kind == "dome":
        d.rectangle([x + 16, y + h - 14, x + 66, y + h - 6], fill=(150, 150, 150))
        d.pieslice([x + 26, y + 2, x + 56, y + 34], 180, 360, fill=col)
        d.rectangle([x + 39, y - 2, x + 43, y + 6], fill=GOLD)
        d.ellipse([x + w - 30, y + 6, x + w - 12, y + 24], fill=(240, 180, 60))
    elif kind == "vote":
        d.rectangle([x + 14, y + h - 24, x + 62, y + h - 6], fill=col)
        d.rectangle([x + 22, y + h - 32, x + 54, y + h - 24], fill=(40, 40, 40))
        d.line([x + 30, y + 6, x + 36, y + 16], fill=RED, width=3)
        d.line([x + 36, y + 16, x + 50, y - 2], fill=RED, width=3)
        d.ellipse([x + w - 30, y + 6, x + w - 12, y + 24], fill=(240, 180, 60))
    elif kind == "balloon":
        d.ellipse([x + 22, y + 2, x + 62, y + 30], fill=RED)
        d.polygon([(x + 34, y + 28), (x + 50, y + 28), (x + 42, y + 38)], fill=RED)
        d.line([x + 42, y + 38, x + 42, y + h - 6], fill=(90, 90, 90), width=2)
        d.rectangle([x + w - 34, y + h - 14, x + w - 8, y + h - 6], fill=(120, 120, 120))
    elif kind == "flames":
        for i, (fx, fh, fc) in enumerate(((18, 20, (220, 90, 30)), (36, 30, (240, 140, 40)),
                                          (56, 18, (220, 90, 30)))):
            d.polygon([(x + fx, y + h - 6), (x + fx + 7, y + h - 6 - fh),
                       (x + fx + 14, y + h - 6)], fill=fc)
        d.ellipse([x + w - 30, y + 6, x + w - 12, y + 24], fill=(200, 200, 200))
    elif kind == "cart":
        d.rectangle([x + 16, y + 10, x + 66, y + h - 12], fill=(250, 250, 250),
                    outline=col, width=2)
        d.text((x + 22, y + 12), "$", font=font(SANS_B, 20), fill=col)
        d.line([x + 60, y + 10, x + 74, y + 2], fill=col, width=3)
        d.ellipse([x + w - 30, y + 6, x + w - 12, y + 24], fill=(240, 180, 60))


def chip_box(d, text, x, y, fnt):
    w = d.textlength(text, font=fnt) + 10
    d.rectangle([x, y, x + w, y + 15], outline=INK, width=1, fill=(255, 255, 255))
    d.text((x + 5, y + 2), text, font=fnt, fill=INK)
    return w


def hero_panel(d, item, x, y, w, h):
    num, place, region, topic, chip, head, detail, why, scene = item
    col = REGION_COLORS[region]
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1, fill=PAPER)
    d.rectangle([x, y, x + w, y + 3], fill=col)
    draw_scene(d, scene, x + 1, y + 4, w - 2, 62, region)
    # number badge
    d.rectangle([x + 6, y + 8, x + 30, y + 30], fill=INK)
    d.text((x + 18, y + 10), str(num), font=font(SANS_B, 15),
           fill=(255, 255, 255), anchor="ma")
    ty = y + 72
    f_tag = font(SANS_B, 10)
    d.text((x + 8, ty), f"{place} \u00b7 {topic}", font=f_tag, fill=col)
    chip_box(d, chip, x + w - 78, ty - 1, font(SANS_B, 9))
    f_head = font(SERIF_B, 18)
    lines = wrap(d, head, f_head, w - 16)
    hy = ty + 18
    for ln in lines[:2]:
        d.text((x + 8, hy), ln, font=f_head, fill=INK)
        hy += 21
    f_det = font(SANS, 11)
    for ln in wrap(d, detail, f_det, w - 16)[:2]:
        d.text((x + 8, hy + 1), ln, font=f_det, fill=(40, 40, 40))
        hy += 14
    f_why = font(SANS_I, 10)
    wl = wrap(d, "WHY IT MATTERS: " + why, f_why, w - 16)
    d.text((x + 8, y + h - 17), wl[0], font=f_why, fill=DARKRED)


def medium_panel(d, item, x, y, w, h):
    num, place, region, topic, chip, head, detail, scene = item
    col = REGION_COLORS[region]
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1, fill=PAPER)
    d.rectangle([x, y, x + w, y + 3], fill=col)
    draw_scene(d, scene, x + 1, y + 4, w - 2, 30, region)
    d.rectangle([x + 5, y + 7, x + 24, y + 24], fill=INK)
    d.text((x + 14.5, y + 8), str(num), font=font(SANS_B, 12),
           fill=(255, 255, 255), anchor="ma")
    ty = y + 40
    f_tag = font(SANS_B, 9)
    d.text((x + 7, ty), f"{place} \u00b7 {topic}", font=f_tag, fill=col)
    chip_box(d, chip, x + w - 66, ty - 1, font(SANS_B, 8))
    f_head = font(SERIF_B, 14)
    hy = ty + 15
    for ln in wrap(d, head, f_head, w - 14)[:2]:
        d.text((x + 7, hy), ln, font=f_head, fill=INK)
        hy += 17
    f_det = font(SANS, 10)
    for ln in wrap(d, detail, f_det, w - 14)[:2]:
        d.text((x + 7, hy + 1), ln, font=f_det, fill=(40, 40, 40))
        hy += 13


def draw_map(d, x, y, w, h):
    """Schematic world map (equirectangular) with numbered pins 1-11."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 232, 222), outline=INK, width=1)

    def px(lon, lat):
        mx = x + (lon + 170) / 360.0 * w
        my = y + (75 - lat) / 130.0 * h
        return (mx, my)

    land = (178, 190, 168)
    outline = (120, 130, 115)
    continents = [
        # North America
        [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 72), (-60, 62),
         (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
         (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
        # Greenland
        [(-58, 64), (-45, 60), (-30, 68), (-40, 76), (-58, 74), (-58, 64)],
        # South America
        [(-80, 10), (-62, 11), (-52, 5), (-35, -8), (-40, -22), (-48, -28),
         (-58, -38), (-70, -52), (-73, -40), (-75, -20), (-80, -5), (-80, 10)],
        # Africa
        [(-17, 15), (-10, 31), (10, 37), (30, 31), (35, 28), (43, 12),
         (51, 11), (40, -10), (35, -25), (20, -35), (12, -18), (-8, 5),
         (-17, 15)],
        # Europe
        [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (18, 56),
         (21, 55), (28, 60), (30, 70), (40, 68), (45, 60), (40, 50),
         (28, 45), (23, 40), (19, 42), (12, 44), (3, 43), (-10, 36)],
        # Asia
        [(45, 60), (60, 70), (100, 76), (140, 72), (170, 66), (162, 60),
         (158, 52), (142, 45), (130, 42), (122, 38), (120, 30), (110, 20),
         (105, 10), (100, 8), (92, 16), (88, 22), (80, 13), (75, 8),
         (70, 24), (60, 25), (52, 28), (48, 30), (45, 40), (40, 50), (45, 60)],
        # SE Asia islands
        [(95, 16), (100, 13), (104, 2), (110, -2), (115, -5), (105, -8),
         (98, -2), (95, 8), (95, 16)],
        # Australia
        [(114, -22), (122, -14), (132, -12), (142, -11), (150, -22),
         (153, -27), (150, -37), (140, -38), (130, -32), (115, -35),
         (114, -22)],
    ]
    for poly in continents:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=land, outline=outline)
    # graticule
    for lon in (-120, -60, 0, 60, 120):
        gx = x + (lon + 170) / 360.0 * w
        d.line([gx, y, gx, y + h], fill=(205, 214, 205), width=1)
    for n, (lon, lat) in PINS.items():
        mx, my = px(lon, lat)
        col = REGION_COLORS[PIN_REGION[n]]
        d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=col, outline=(255, 255, 255), width=2)
        d.text((mx, my - 1), str(n), font=font(SANS_B, 11),
               fill=(255, 255, 255), anchor="mm")


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 16  # margin

    # ---------- masthead ----------
    d.rectangle([M, 10, W - M, 11], fill=INK)
    d.text((W // 2, 16), "THE WORLD IN ONE DAY", font=font(SANS_B, 12),
           fill=INK, anchor="ma")
    d.text((W // 2, 34), "SATURDAY 28 NOVEMBER 2026",
           font=font(SERIF_B, 40), fill=INK, anchor="ma")
    d.rectangle([M, 80, W - M, 82], fill=RED)
    d.text((W // 2, 87), "34 DATED STORIES \u00b7 10 REGIONS \u00b7 12 FIELDS \u00b7 "
           "ALL FROM SATURDAY 28 NOVEMBER 2026",
           font=font(SANS_B, 12), fill=INK, anchor="ma")
    d.text((W // 2, 106), "Taiwan votes nuclear back in  \u00b7  US ship disabled off Iran  "
           "\u00b7  School blast kills 10 in Kunar",
           font=font(SERIF_I, 14), fill=RED, anchor="ma")

    # ---------- DAY IN NUMBERS ----------
    y0 = 128
    d.rectangle([M, y0, W - M, y0 + 52], fill=NAVY)
    d.text((M + 8, y0 + 4), "THE DAY\nIN NUMBERS", font=font(SANS_B, 10),
           fill=(255, 255, 255))
    bw = (W - 2 * M - 92) // 6
    for i, (big, small) in enumerate(NUMBERS):
        bx = M + 92 + i * bw
        d.line([bx, y0 + 6, bx, y0 + 46], fill=(120, 140, 180), width=1)
        d.text((bx + bw // 2, y0 + 4), big, font=font(SERIF_B, 19),
               fill=(255, 210, 90), anchor="ma")
        for j, ln in enumerate(small.split("\n")):
            d.text((bx + bw // 2, y0 + 27 + j * 11), ln, font=font(SANS, 9),
                   fill=(230, 230, 230), anchor="ma")

    # ---------- region bar ----------
    y0 = 188
    d.text((M, y0), "STORIES BY REGION:", font=font(SANS_B, 10), fill=INK)
    cx = M + 118
    f_chip = font(SANS_B, 10)
    for name, count in REGION_COUNTS:
        label = f"{name.upper()} {count}"
        tw = d.textlength(label, font=f_chip) + 12
        col = REGION_COLORS[name]
        d.rounded_rectangle([cx, y0 - 2, cx + tw, y0 + 13], radius=7, fill=col)
        d.text((cx + tw // 2, y0), label, font=f_chip,
               fill=(255, 255, 255), anchor="ma")
        cx += tw + 5

    # ---------- timeline ----------
    y0 = 210
    d.text((M, y0), "THE DAY IN UTC", font=font(SANS_B, 11), fill=INK)
    d.line([M + 108, y0 + 7, W - M, y0 + 7], fill=LIGHTGREY, width=1)
    tw = (W - 2 * M) // 6
    for i, (t, txt) in enumerate(TIMELINE):
        tx = M + i * tw
        d.text((tx, y0 + 16), t, font=font(SERIF_B, 15), fill=RED)
        for j, ln in enumerate(txt.split("\n")):
            d.text((tx, y0 + 36 + j * 12), ln, font=font(SANS, 10),
                   fill=(40, 40, 40))

    # ---------- hero panels ----------
    y0 = 268
    hw = (W - 2 * M - 16) // 3
    for i, item in enumerate(HEROES):
        hero_panel(d, item, M + i * (hw + 8), y0, hw, 186)

    # ---------- medium panels ----------
    y0 = 462
    mw = (W - 2 * M - 24) // 4
    mh = 128
    for r in range(2):
        for c in range(4):
            item = MEDIUM[r * 4 + c]
            medium_panel(d, item, M + c * (mw + 8), y0 + r * (mh + 8), mw, mh)

    # ---------- map + ALSO ON ----------
    y0 = 734
    d.text((M, y0), "WHERE IT HAPPENED \u00b7 SCENES 1\u201311",
           font=font(SANS_B, 11), fill=INK)
    map_x, map_y, map_w, map_h = M, y0 + 18, 330, 118
    draw_map(d, map_x, map_y, map_w, map_h)
    # region legend under map
    ly = map_y + map_h + 5
    f_leg = font(SANS, 9)
    for i, (name, count) in enumerate(REGION_COUNTS):
        col_x = map_x + (i % 2) * 168
        row_y = ly + (i // 2) * 12
        col = REGION_COLORS[name]
        d.ellipse([col_x, row_y + 1, col_x + 8, row_y + 9], fill=col)
        d.text((col_x + 12, row_y), f"{name} ({count})", font=f_leg, fill=INK)

    ax = M + 346
    aw = W - M - ax
    d.text((ax, y0), "ALSO ON SATURDAY 28 NOVEMBER \u2014 23 MORE DATED BRIEFS",
           font=font(SANS_B, 11), fill=INK)
    f_num = font(SANS_B, 11)
    f_pl = font(SANS_B, 10)
    f_tx = font(SANS, 10)
    col_w = (aw - 14) // 2
    for i, (num, place, region, head) in enumerate(ALSO_ON):
        col_i = i // 12
        row_i = i % 12
        lx = ax + col_i * (col_w + 14)
        lyy = y0 + 20 + row_i * 15
        col = REGION_COLORS[region]
        d.text((lx, lyy), f"{num}.", font=f_num, fill=col)
        px = lx + 24
        d.text((px, lyy), place, font=f_pl, fill=INK)
        pw = d.textlength(place, font=f_pl)
        rest = head
        # fit headline into remaining width, cutting at a word boundary
        avail = col_w - 24 - pw - 6
        while rest and d.textlength(rest, font=f_tx) > avail:
            cut = rest.rfind(" ")
            rest = rest[:cut] if cut > 0 else rest[:-1]
        if rest != head:
            rest = rest.rstrip(" ,;") + "\u2026"
        d.text((px + pw + 5, lyy), rest, font=f_tx, fill=(40, 40, 40))

    # ---------- DATE CHECK ----------
    y0 = 940
    d.rectangle([M, y0, W - M, y0 + 40], outline=INK, width=1, fill=(255, 255, 255))
    f_dc = font(SANS, 10)
    d.text((M + 8, y0 + 3),
           "DATE CHECK \u2014 Left out as other days' news: Mackenzie cult verdict (Fri 27 Nov) \u00b7 "
           "Lebanon PM peacekeepers plan (Fri 27 Nov) \u00b7 Argentina printing ban (Thu 26 Nov)",
           font=f_dc, fill=INK)
    d.text((M + 8, y0 + 17),
           "Thanksgiving storm damage (26\u201327 Nov; only Sat 28 Nov shown) \u00b7 Wall St's best week "
           "(Fri 27 Nov close).  Not yet: Spain election results (Sun 29 Nov) \u00b7 Qatar GP (Sun 29 Nov).",
           font=f_dc, fill=INK)
    d.text((M + 8, y0 + 29),
           "Every story above happened or was first reported on Sat 28 Nov 2026.",
           font=font(SANS_B, 10), fill=INK)

    # ---------- footer ----------
    y0 = 982
    d.text((M, y0),
           "HOW SURE:  Official = authority record  \u00b7  Confirmed = 2+ wires  \u00b7  "
           "Reported = 1 outlet  \u00b7  CLAIM = unverified side",
           font=font(SANS_B, 10), fill=INK)
    d.text((M, y0 + 13),
           "Every story happened or was first reported Saturday 28 November 2026. "
           "No speculation shown as fact.  Original vector art & map.",
           font=font(SANS, 10), fill=INK)
    d.text((M, y0 + 26),
           "Sources: Reuters, AP, BBC, Al Jazeera, Guardian, AFP, CEC Taiwan, USGS, "
           "Adobe Analytics, FDIC, France 24, CBS, SCMP.",
           font=font(SANS, 9), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
