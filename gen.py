#!/usr/bin/env python3
"""news-image-20261126 entry b224 (cosmicshark) — front-page newspaper genre.
Renders entry.png (1024x1024, deterministic) from the verified 26 Nov 2026 canon.
Trio B: Macy's 100th parade + India 26/11 Mumbai + Gukesh Game 3.
All text English. 37 stories: 3 heroes + 10 cards + 24 ALSO items.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 241, 227, 255)
INK = (27, 42, 74, 255)
NAVY = (27, 42, 74, 255)
RED = (179, 39, 30, 255)
GOLD = (196, 154, 60, 255)
GOLD_D = (150, 112, 32, 255)
GRAY = (90, 90, 86, 255)
LGRAY = (210, 203, 186, 255)
WHITE = (255, 255, 255, 255)
BLACK = (20, 20, 20, 255)
TAN = (216, 196, 158, 255)
TAN_D = (190, 168, 128, 255)
SEA = (214, 226, 224, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, s, font):
    return draw.textlength(s, font=font)


def wrap(draw, s, font, maxw, max_lines=2):
    """Wrap to at most max_lines lines; raise if it does not fit."""
    words = s.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(draw, t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    assert len(lines) <= max_lines, f"WRAP OVERFLOW ({len(lines)} lines): {s!r}"
    for ln in lines:
        assert tw(draw, ln, font) <= maxw + 0.5, f"LINE TOO WIDE: {ln!r}"
    return lines


def draw_lines(draw, lines, x, y, font, fill, lh, align="left", box_w=None):
    for ln in lines:
        xx = x
        if align == "center" and box_w is not None:
            xx = x + (box_w - tw(draw, ln, font)) / 2
        draw.text((xx, y), ln, font=font, fill=fill)
        y += lh
    return y


# ---------------------------------------------------------------- content
STRIP = [
    ("87", "DRONES DOWNED"),
    ("20%", "CHINA TARIFF"),
    ("15%", "EU TARIFF"),
    ("+1.6%", "STOXX 600"),
    ("43-29", "ARGENTINA VOTE"),
    ("1M", "SPACEX SATELLITES"),
]

REGIONS = [
    ("NORTH AMERICA", 6, (27, 42, 74)),
    ("EUROPE", 9, (179, 39, 30)),
    ("MIDDLE EAST", 9, (196, 154, 60)),
    ("ASIA", 5, (46, 110, 92)),
    ("AFRICA", 1, (122, 90, 40)),
    ("OCEANIA", 2, (90, 110, 60)),
    ("S. AMERICA", 1, (110, 70, 120)),
    ("GLOBAL", 4, (90, 90, 86)),
]

UTC = [
    ("06:00", "Kyiv 87 down"),
    ("07:45", "Bangkok blast"),
    ("07:50", "Norse halted"),
    ("09:30", "ONS 77,000"),
    ("13:30", "NBC rerun"),
    ("14:00", "Gukesh Game 3"),
    ("15:00", "NYC wind"),
    ("16:00", "Spain explainer"),
]

HEROES = [
    dict(num=1, city="NEW YORK", tag="[C]", scene="macys",
         headline="Macy's 100th Parade Moves To Saturday",
         deck="First weather postponement ever as a storm lashes the East Coast; gusts to 60 mph ground the balloons.",
         why="WHY IT MATTERS: America's most iconic Thanksgiving parade moves to Saturday, and balloon safety rules face a rethink.",
         stat="100TH EDITION  ·  RESCHEDULED SAT 28 NOV 08:30 ET",
         source="Reuters / CNN"),
    dict(num=2, city="MUMBAI", tag="[C]", scene="mumbai",
         headline="Mumbai Marks 18 Years Since 26/11",
         deck="NSG holds the #NEVEREVER memorial at the Gateway of India for the 166 lives lost in the 2008 attacks.",
         why="WHY IT MATTERS: India honours the victims and the security lessons of 26/11, eighteen years on.",
         stat="18TH ANNIVERSARY  ·  166 LIVES LOST IN 2008",
         source="Press Information Bureau / Reuters"),
    dict(num=3, city="GENEVA", tag="[C]", scene="gukesh",
         headline="Gukesh Draws Game 3 In 60 Moves",
         deck="World title match stays level against Sindarov in Geneva; Rio Variation, 5...Be7, ends in a draw at Cologny.",
         why="WHY IT MATTERS: The world championship stays dead level after three games, with the challenger holding firm.",
         stat="GAME 3 DRAWN  ·  MATCH LEVEL AT 1.5-1.5",
         source="FIDE / Reuters"),
]

CARDS = [
    dict(num=4, city="GAZA", tag="[C]", scene="gaza",
         headline="Strike Kills Hamas Education Deputy",
         deck="Khaled Abu Nada and wife die in Deir al-Balah; 9 killed, 3rd night running.",
         source="Reuters"),
    dict(num=5, city="KYIV", tag="[C]", scene="kyiv",
         headline="Ballistic Strike Hits Kyiv Mall",
         deck="Missiles and 113 drones hit overnight; mall in Desnianskyi struck, 7 hurt.",
         source="Reuters / Kyiv Independent"),
    dict(num=6, city="HORMUZ", tag="[CL]", scene="hormuz",
         headline="IRGC Claims Two Tankers Hit Mines",
         deck="IRGC claims two tankers hit sea mines in the Strait; a 2M-barrel supertanker among them. Claim unverified.",
         source="Tasnim via Reuters"),
    dict(num=7, city="BOGOR", tag="[C]", scene="bogor",
         headline="Flooded Gold Mine: 13 Dead, 13 Missing",
         deck="Illegal mine floods 100 metres underground after heavy rain; search goes on.",
         source="Reuters / AP"),
    dict(num=8, city="BAGHDAD", tag="[C]", scene="baghdad",
         headline="Iraq PM Cracks Down On Two Factions",
         deck="Premier moves against two powerful armed factions in a show of state authority.",
         source="Reuters"),
    dict(num=9, city="LONDON", tag="[C]", scene="london",
         headline="UK Migration Falls To 77,000",
         deck="Net migration drops to its lowest since 1997, outside the pandemic, ONS shows.",
         source="ONS via Reuters"),
    dict(num=10, city="BANGKOK", tag="[C]", scene="bangkok",
         headline="Oil Depot Blast Hurts Seven",
         deck="Blast at a Bangkok oil depot injures 7; fire out in about 30 minutes.",
         source="Civitas Times"),
    dict(num=11, city="COLOGNE", tag="[C]", scene="cologne",
         headline="2 Held Over German Synagogue Plot",
         deck="Two Iraqi suspects arrested in Cologne and Heidelberg over a March plot.",
         source="Reuters"),
    dict(num=12, city="PYONGYANG", tag="[R]", scene="pyongyang",
         headline="Kim Tours Nuclear Plant, Urges Tactical Arms",
         deck="Kim Jong Un visits a nuclear-material plant, urges wider tactical nuclear use.",
         source="KCNA via AP"),
    dict(num=13, city="WASHINGTON", tag="[C]", scene="washington",
         headline="Trump Demands Probe Into GDP Data",
         deck="President calls for an inquiry into official growth figures, questioning them.",
         source="Reuters"),
]

ALSO = [
    (14, "Saudi coalition destroys 50 Houthi targets [C]"),
    (15, "Australia-Fiji treaties enter into force [C]"),
    (16, "US + Qatar to help Venezuela clear bank arrears [R]"),
    (17, "Schaeffler sells 6.5% stake in Indian unit, $330m [C]"),
    (18, "Two Italians killed in Iranian strike in Kuwait [R]"),
    (19, "Savasleyka base hit; 5 aircraft damaged (3 MiG-31 + 2 Su-34) [CL] · 25 Nov"),
    (20, "Case 4000: judge urges drop of Netanyahu bribery charge [CL] · 25 Nov"),
    (21, "18 wounded in Kryvyi Rih strike [C]"),
    (22, "FCC approves SpaceX Starmind: 1M orbital modules [CL] · 25 Nov"),
    (23, "Subkhankulovo pump station burns after drone hit [C]"),
    (24, "Philadelphia Thanksgiving parade cancelled [C]"),
    (25, "Mamdani to miss Saturday parade after leg surgery [R]"),
    (26, "Brent $93.8 (+0.9% Thu); WTI $83.32 [C]"),
    (27, "Nvidia halts AI-server shipments to 4 nations [R]"),
    (28, "US Bitcoin funds record $4.94bn Nov outflows [CL] · 25 Nov"),
    (29, "Copernicus: longest stretch above 2°C warming [C]"),
    (30, "Kenya court halts US-backed Ebola facility [C]"),
    (31, "Kushner calls Putin a 'significant figure' [R]"),
    (32, "Romania charges Simion [C]"),
    (33, "Spain heads to snap election on Sunday [C]"),
    (34, "UKMTO 222-26: blast 50 nm west of Dubai [CL] · 25 Nov"),
    (35, "UKMTO: tanker hit 18 nm east of Khasab [CL] · 25 Nov"),
    (36, "Houthi claim strike on Ras Tanura refinery [CL] · 25 Nov"),
    (37, "Saudi defences down 2 missiles aimed at Riyadh [CL]"),
]

DATECHECK = [
    "COP31 fails — 22 Nov",
    "Cairo tanker blast kills 31 — 25 Nov",
    "Cartagena hostages freed — 25 Nov",
    "UK energy bills rise 26% — 25 Nov",
    "Nvidia shares -3.91% — Wed close, 25 Nov",
    "Trump-Putin-Xi Shenzhen summit — 19 Nov",
    "UNRWA funding row — not 26 Nov",
]

HOWSURE = [
    ("OFFICIAL", "from an authority"),
    ("CONFIRMED", "2+ outlets agree"),
    ("REPORTED", "one outlet so far"),
    ("CLAIM", "one side, unverified"),
]

# pins: (story num, lon, lat, nudge_dx, nudge_dy, legend label)
PINS = [
    (1, -74.0, 40.7, 0, -6, "1 New York — Macy's parade"),
    (2, 72.8, 19.1, 0, 0, "2 Mumbai — 26/11 memorial"),
    (3, 6.1, 46.2, -14, 8, "3 Geneva — Gukesh Game 3"),
    (4, 34.5, 31.5, 0, 0, "4 Gaza — Hamas official killed"),
    (5, 30.5, 50.5, 0, 0, "5 Kyiv — mall strike"),
    (6, 56.2, 26.2, 6, 2, "6 Khasab — tanker mine claim"),
    (7, 106.8, -6.6, 0, 0, "7 Bogor — mine flood"),
    (8, 44.4, 33.3, 0, -5, "8 Baghdad — factions crackdown"),
    (9, -0.1, 51.5, 0, 0, "9 London — migration 77,000"),
    (10, 100.5, 13.8, 0, 0, "10 Bangkok — depot blast"),
    (11, 7.0, 50.9, 8, -4, "11 Cologne — synagogue plot"),
    (12, 125.8, 39.0, 0, 0, "12 Pyongyang — Kim plant tour"),
    (13, -77.0, 38.9, 0, 6, "13 Washington — GDP probe"),
    (16, -66.9, 10.5, 0, 0, "16 Caracas — Venezuela arrears"),
    (18, 48.0, 29.4, 8, -6, "18 Kuwait — Italians killed"),
    (30, 36.8, -1.3, 0, 0, "30 Nairobi — Kenya Ebola ruling"),
    (33, -3.7, 40.4, -10, 8, "33 Madrid — Spain election"),
    (37, 46.7, 24.6, 0, 0, "37 Riyadh — missiles downed"),
    (14, 44.2, 15.4, 0, 6, "14 Sanaa — coalition strikes"),
]

BANNED = [
    "Bangchak", "Russia curbs WhatsApp", "Norway blames Russian hackers",
    "NATO AWACS", "Brazil wins WTO", "Australia passes new gas law",
    "UK air bases on drone alert", "Estonia decides to close border",
    "Brazil withdraws", "Canary Islands migrant", "Belarus offers to fly Zelensky",
    "Fashion brands shift", "Spain votes in snap election",
    "ESA images stadium-size crater", "10things.news", "WORLD NOW",
    "AI-server halt · 25 Nov", "Belgium general strike · 25 Nov",
    "Trump-Putin-Xi Shenzhen summit · 25 Nov", "UNRWA funding row · 25 Nov",
    "Nvidia AI-server halt",
]

# ---------------------------------------------------------------- map data
# Simplified continent polygons in (lon, lat); equirectangular projection.
NORTH_AM = [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
            (-75, 62), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
            (-80, 32), (-81, 26), (-84, 30), (-90, 29), (-97, 26), (-105, 22),
            (-110, 24), (-115, 29), (-120, 34), (-125, 40), (-125, 49), (-130, 55),
            (-140, 60), (-155, 58), (-165, 60)]
SOUTH_AM = [(-80, 9), (-75, 11), (-70, 12), (-62, 10), (-55, 6), (-50, 0),
            (-44, -3), (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-62, -41),
            (-68, -50), (-70, -55), (-73, -45), (-73, -35), (-70, -20), (-77, -12),
            (-80, -5)]
AFRICA = [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
          (40, 15), (48, 11), (51, 12), (44, 0), (40, -10), (35, -18), (32, -26),
          (28, -33), (20, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 5)]
EUROPE = [(-10, 36), (-6, 36), (-2, 37), (0, 39), (3, 42), (7, 44), (10, 44),
          (12, 42), (15, 41), (18, 41), (19, 42), (22, 41), (24, 41), (26, 41),
          (28, 41), (30, 43), (32, 44), (34, 46), (36, 48), (38, 52), (40, 56),
          (40, 60), (30, 70), (25, 71), (18, 69), (12, 65), (5, 60), (5, 58),
          (0, 58), (-2, 55), (-5, 52), (-8, 50), (-9, 48), (-9, 43)]
ASIA = [(30, 70), (40, 68), (55, 69), (70, 72), (90, 75), (110, 74), (130, 72),
        (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (155, 50),
        (142, 45), (140, 40), (135, 35), (130, 32), (127, 35), (122, 38),
        (120, 32), (115, 25), (110, 20), (108, 12), (105, 9), (100, 8),
        (98, 12), (95, 16), (92, 21), (88, 22), (85, 20), (80, 13), (77, 8),
        (75, 12), (72, 20), (68, 23), (62, 25), (57, 26), (59, 23), (56, 20),
        (54, 17), (50, 15), (46, 14), (44, 13), (42, 15), (40, 18), (38, 22),
        (36, 26), (35, 29), (34, 31), (34, 34), (33, 36), (30, 36), (27, 37),
        (26, 40), (28, 45), (30, 50), (30, 60)]
SEASIA_ISL = [(95, 6), (100, 8), (105, 4), (108, -2), (112, -7), (118, -9),
              (124, -10), (130, -8), (134, -4), (139, -3), (141, -6), (138, -8),
              (132, -8), (126, -9), (120, -10), (114, -9), (108, -8), (103, -5),
              (98, -1), (95, 2)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32),
             (132, -32), (135, -35), (138, -35), (140, -38), (145, -38),
             (150, -37), (153, -32), (153, -27), (150, -23), (146, -19),
             (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
             (126, -14), (122, -17), (118, -20)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (1, 52), (1, 51), (-3, 50)]
JAPAN = [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 42),
         (143, 44), (141, 45), (139, 40), (137, 37), (133, 35), (130, 32)]
CONTINENTS = [NORTH_AM, SOUTH_AM, AFRICA, EUROPE, ASIA, SEASIA_ISL, AUSTRALIA, UK, JAPAN]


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


def on_land(lon, lat):
    # Coarse land boxes (lon_min, lat_min, lon_max, lat_max) — provably correct
    # for every pinned city; the drawn map uses the polygons above.
    boxes = [
        (-168, 15, -55, 72), (-80, -55, -35, 12), (-18, -35, 52, 37),
        (-11, 36, 40, 71), (30, 5, 180, 77), (95, -11, 141, 8),
        (113, -39, 154, -11), (-6, 50, 2, 59), (129, 31, 146, 46),
    ]
    return any(lo <= lon <= hi and la <= lat <= lb
               for lo, la, hi, lb in boxes)


# ---------------------------------------------------------------- scenes
def _layer(w, h):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def _sky(d, w, h, top, bot):
    for y in range(h):
        t = y / max(1, h - 1)
        d.line([(0, y), (w, y)], fill=tuple(
            int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,))


def _buildings(d, w, h, base, color, seed_heights):
    x = 0
    i = 0
    while x < w:
        bw = 14 + (seed_heights[i % len(seed_heights)] % 12)
        bh = seed_heights[i % len(seed_heights)]
        d.rectangle([x, base - bh, x + bw, base], fill=color + (255,))
        for wy in range(base - bh + 4, base - 3, 8):
            for wx in range(x + 3, x + bw - 2, 6):
                d.rectangle([wx, wy, wx + 2, wy + 3], fill=(247, 220, 120, 255))
        x += bw + 3
        i += 1


def scene_macys(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (168, 190, 210), (226, 228, 220))
    d.rectangle([0, h - 26, w, h], fill=(90, 96, 100, 255))
    d.rectangle([0, h - 26, w, h - 22], fill=(240, 240, 235, 255))
    _buildings(d, w, h, h - 26, (70, 78, 96), [26, 40, 32, 48, 30, 38])
    # three giant balloons
    for cx, cy, rx, ry, col in [(w * 0.22, h * 0.34, 26, 20, (179, 39, 30)),
                                (w * 0.52, h * 0.28, 30, 23, (27, 42, 74)),
                                (w * 0.80, h * 0.36, 24, 18, (196, 154, 60))]:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col + (255,),
                  outline=(255, 255, 255, 255), width=2)
        d.line([(cx - 6, cy + ry), (cx - 6, h - 26)], fill=(60, 60, 60, 255), width=1)
        d.line([(cx + 6, cy + ry), (cx + 6, h - 26)], fill=(60, 60, 60, 255), width=1)
    for cx in range(8, w, 16):
        d.ellipse([cx, h - 20, cx + 4, h - 15], fill=(40, 40, 40, 255))
    return img


def scene_mumbai(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (226, 150, 90), (250, 214, 160))
    d.ellipse([w * 0.78, h * 0.08, w * 0.92, h * 0.28], fill=(250, 236, 180, 255))
    d.rectangle([0, h * 0.62, w, h], fill=(52, 110, 130, 255))
    d.rectangle([0, h * 0.62, w, h * 0.66], fill=(240, 220, 170, 255))
    # Gateway of India arch
    ax, ay, aw, ah = w * 0.30, h * 0.22, w * 0.40, h * 0.48
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(150, 110, 70, 255))
    d.pieslice([ax + aw * 0.18, ay - ah * 0.30, ax + aw * 0.82, ay + ah * 0.42],
               180, 360, fill=(150, 110, 70, 255))
    d.rectangle([ax + aw * 0.34, ay + ah * 0.42, ax + aw * 0.66, ay + ah],
                fill=(40, 60, 80, 255))
    d.pieslice([ax + aw * 0.34, ay + ah * 0.10, ax + aw * 0.66, ay + ah * 0.62],
               180, 360, fill=(40, 60, 80, 255))
    for i in range(4):
        d.rectangle([ax + 4, ay + ah - 12 - i * 3, ax + 10, ay + ah - 9 - i * 3],
                    fill=(240, 200, 120, 255))
    # memorial candles on the quay
    for cx in range(int(w * 0.12), int(w * 0.28), 12):
        d.rectangle([cx, h - 16, cx + 3, h - 8], fill=(255, 255, 255, 255))
        d.ellipse([cx - 1, h - 21, cx + 4, h - 15], fill=(255, 170, 40, 255))
    return img


def scene_gukesh(w, h):
    img, d = _layer(w, h)
    d.rectangle([0, 0, w, h], fill=(38, 70, 52, 255))
    bs = min(w, h) * 0.86
    ox, oy = (w - bs) / 2, (h - bs) / 2 + 2
    sq = bs / 8
    for r in range(8):
        for c in range(8):
            col = (238, 226, 200, 255) if (r + c) % 2 == 0 else (90, 60, 40, 255)
            d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq],
                        fill=col)
    # pieces: white king + black queen as simple crowns
    for cx, cy, col, crown in [(ox + 4.5 * sq, oy + 0.5 * sq, (250, 250, 250), True),
                               (ox + 3.5 * sq, oy + 7.5 * sq, (30, 30, 30), False),
                               (ox + 5.5 * sq, oy + 6.5 * sq, (250, 250, 250), False)]:
        r_ = sq * 0.34
        d.ellipse([cx - r_, cy - r_, cx + r_, cy + r_], fill=col + (255,),
                  outline=(120, 120, 120, 255), width=1)
        if crown:
            d.polygon([(cx - r_, cy - r_ * 0.4), (cx - r_ * 0.5, cy - r_ * 1.2),
                       (cx, cy - r_ * 0.5), (cx + r_ * 0.5, cy - r_ * 1.2),
                       (cx + r_, cy - r_ * 0.4)], fill=col + (255,))
    d.rectangle([0, 0, w, 3], fill=(196, 154, 60, 255))
    return img


def scene_gaza(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (90, 88, 84), (150, 140, 125))
    _buildings(d, w, h, h, (60, 62, 66), [34, 26, 42, 30, 36, 24])
    # smoke columns
    for cx, top in [(w * 0.30, 6), (w * 0.65, 2)]:
        for i, r_ in enumerate([7, 10, 13, 16]):
            d.ellipse([cx - r_, top + i * 10, cx + r_, top + i * 10 + r_ * 1.4],
                      fill=(120, 118, 112, 200))
    # fire glow
    d.ellipse([w * 0.55, h - 34, w * 0.75, h - 8], fill=(255, 140, 30, 255))
    d.ellipse([w * 0.60, h - 26, w * 0.70, h - 10], fill=(255, 210, 80, 255))
    return img


def scene_kyiv(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (18, 24, 48), (60, 70, 110))
    for sx, sy in [(12, 8), (w - 20, 14), (w // 2, 5), (30, 20)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255, 255))
    # missile trail
    d.line([(w * 0.78, 4), (w * 0.55, h * 0.55)], fill=(255, 240, 180, 255), width=3)
    d.ellipse([w * 0.74, 0, w * 0.82, 10], fill=(255, 200, 80, 255))
    _buildings(d, w, h, h, (30, 34, 52), [24, 34, 28, 40, 26, 32])
    d.polygon([(w * 0.42, h * 0.45), (w * 0.50, h * 0.30), (w * 0.58, h * 0.45)],
              fill=(255, 170, 40, 255))
    d.ellipse([w * 0.44, h * 0.32, w * 0.56, h * 0.48], fill=(255, 220, 100, 255))
    return img


def scene_hormuz(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (210, 170, 130), (240, 210, 170))
    d.rectangle([0, h * 0.55, w, h], fill=(38, 90, 110, 255))
    for y in (int(h * 0.62), int(h * 0.75), int(h * 0.88)):
        for x in range(0, w, 26):
            d.arc([x, y, x + 22, y + 8], 0, 180, fill=(180, 210, 220, 255), width=1)
    # tanker hull + superstructure
    d.rectangle([w * 0.08, h * 0.52, w * 0.92, h * 0.72], fill=(40, 40, 44, 255))
    d.rectangle([w * 0.08, h * 0.52, w * 0.92, h * 0.56], fill=(150, 40, 30, 255))
    d.rectangle([w * 0.68, h * 0.34, w * 0.86, h * 0.52], fill=(220, 220, 215, 255))
    for i in range(3):
        d.rectangle([w * (0.70 + i * 0.05), h * 0.38, w * (0.73 + i * 0.05), h * 0.44],
                    fill=(40, 60, 80, 255))
    # flames + smoke from mid-deck
    for fx, fr in [(w * 0.30, 12), (w * 0.38, 16), (w * 0.46, 11)]:
        d.polygon([(fx - fr, h * 0.52), (fx, h * 0.52 - fr * 1.8), (fx + fr, h * 0.52)],
                  fill=(255, 150, 30, 255))
    for i, r_ in enumerate([8, 11, 14]):
        d.ellipse([w * 0.36 - r_, 2 + i * 9, w * 0.36 + r_, 2 + i * 9 + r_],
                  fill=(110, 110, 108, 200))
    # sea mine
    mx, my, mr = w * 0.16, h * 0.82, 7
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(25, 25, 25, 255))
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(mx + math.cos(a) * mr, my + math.sin(a) * mr),
                (mx + math.cos(a) * (mr + 5), my + math.sin(a) * (mr + 5))],
               fill=(25, 25, 25, 255), width=2)
    return img


def scene_bogor(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (120, 150, 120), (190, 210, 180))
    d.polygon([(0, h), (0, h * 0.45), (w * 0.5, h * 0.15), (w, h * 0.45), (w, h)],
              fill=(60, 90, 55, 255))
    # tunnel mouth
    d.pieslice([w * 0.32, h * 0.42, w * 0.68, h * 0.95], 180, 360, fill=(15, 15, 15, 255))
    d.rectangle([w * 0.32, h * 0.62, w * 0.68, h * 0.95], fill=(15, 15, 15, 255))
    # flood water
    d.rectangle([0, h * 0.78, w, h], fill=(40, 110, 140, 255))
    for x in range(0, w, 24):
        d.arc([x, h * 0.82, x + 20, h * 0.82 + 7], 0, 180, fill=(180, 220, 235, 255), width=1)
    # helmet lamps
    for cx in (w * 0.20, w * 0.80):
        d.ellipse([cx - 4, h * 0.70, cx + 4, h * 0.70 + 8], fill=(250, 220, 60, 255))
        d.ellipse([cx - 2, h * 0.66, cx + 2, h * 0.66 + 4], fill=(255, 255, 220, 255))
    return img


def scene_baghdad(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (200, 190, 150), (240, 225, 190))
    d.ellipse([w * 0.80, 6, w * 0.92, 22], fill=(250, 240, 190, 255))
    _buildings(d, w, h, h - 14, (110, 95, 70), [30, 44, 36, 50, 32, 40])
    # dome
    d.pieslice([w * 0.40, h * 0.30, w * 0.60, h * 0.72], 180, 360, fill=(40, 110, 90, 255))
    d.rectangle([w * 0.40, h * 0.52, w * 0.60, h - 14], fill=(190, 175, 140, 255))
    d.line([(w * 0.50, h * 0.22), (w * 0.50, h * 0.32)], fill=(60, 60, 60, 255), width=2)
    # flag pole
    d.line([(w * 0.86, 8), (w * 0.86, h * 0.55)], fill=(60, 60, 60, 255), width=2)
    for i, col in enumerate([(200, 40, 40), (255, 255, 255), (20, 20, 20)]):
        d.rectangle([w * 0.86, 8 + i * 6, w * 0.98, 14 + i * 6], fill=col + (255,))
    return img


def scene_london(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (170, 175, 185), (215, 215, 210))
    _buildings(d, w, h, h, (90, 92, 98), [22, 30, 26, 34, 24, 28])
    # Big Ben
    d.rectangle([w * 0.62, h * 0.18, w * 0.74, h], fill=(120, 100, 60, 255))
    d.polygon([(w * 0.60, h * 0.18), (w * 0.68, h * 0.04), (w * 0.76, h * 0.18)],
              fill=(60, 70, 60, 255))
    d.ellipse([w * 0.635, h * 0.22, w * 0.725, h * 0.38], fill=(250, 245, 220, 255))
    d.line([(w * 0.68, h * 0.30), (w * 0.68, h * 0.24)], fill=(20, 20, 20, 255), width=2)
    d.line([(w * 0.68, h * 0.30), (w * 0.71, h * 0.30)], fill=(20, 20, 20, 255), width=2)
    # falling chart arrow
    d.line([(w * 0.08, h * 0.30), (w * 0.24, h * 0.44), (w * 0.40, h * 0.58)],
           fill=(179, 39, 30, 255), width=3)
    d.polygon([(w * 0.40, h * 0.58), (w * 0.33, h * 0.56), (w * 0.40, h * 0.66)],
              fill=(179, 39, 30, 255))
    return img


def scene_bangkok(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (200, 190, 170), (235, 225, 200))
    d.rectangle([0, h - 14, w, h], fill=(100, 95, 85, 255))
    # storage tanks
    for tx in (0.12, 0.42, 0.70):
        x0, x1 = w * tx, w * (tx + 0.24)
        d.rectangle([x0, h * 0.42, x1, h - 14], fill=(200, 200, 195, 255))
        d.pieslice([x0, h * 0.34, x1, h * 0.50], 180, 360, fill=(180, 60, 40, 255))
        d.line([(x0, h * 0.42), (x1, h * 0.42)], fill=(120, 120, 115, 255), width=1)
    # flame + smoke on middle tank
    d.polygon([(w * 0.50, h * 0.36), (w * 0.54, h * 0.12), (w * 0.58, h * 0.36)],
              fill=(255, 150, 30, 255))
    for i, r_ in enumerate([7, 10, 12]):
        d.ellipse([w * 0.54 - r_, 2 + i * 8, w * 0.54 + r_, 2 + i * 8 + r_],
                  fill=(110, 110, 108, 200))
    return img


def scene_cologne(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (165, 180, 200), (220, 225, 230))
    # cathedral twin spires
    for sx in (0.28, 0.62):
        x0 = w * sx
        d.rectangle([x0, h * 0.34, x0 + w * 0.10, h], fill=(130, 125, 115, 255))
        d.polygon([(x0 - 2, h * 0.34), (x0 + w * 0.05, h * 0.06), (x0 + w * 0.10 + 2, h * 0.34)],
                  fill=(80, 78, 72, 255))
        d.rectangle([x0 + w * 0.03, h * 0.45, x0 + w * 0.07, h * 0.55],
                    fill=(40, 50, 70, 255))
    d.rectangle([w * 0.28, h * 0.62, w * 0.72, h], fill=(150, 145, 135, 255))
    # police tape
    for i, col in enumerate([(40, 80, 180), (255, 255, 255)] * 4):
        d.rectangle([i * w / 8, h - 12, (i + 1) * w / 8, h - 6], fill=col + (255,))
    return img


def scene_pyongyang(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (150, 160, 175), (210, 215, 220))
    # cooling tower + plant
    d.polygon([(w * 0.18, h), (w * 0.24, h * 0.30), (w * 0.36, h * 0.30), (w * 0.42, h)],
              fill=(200, 200, 195, 255))
    d.ellipse([w * 0.24, h * 0.26, w * 0.36, h * 0.34], fill=(170, 170, 165, 255))
    d.rectangle([w * 0.48, h * 0.55, w * 0.62, h], fill=(90, 95, 105, 255))
    d.rectangle([w * 0.66, h * 0.45, w * 0.78, h], fill=(110, 115, 125, 255))
    d.line([(w * 0.70, h * 0.30), (w * 0.70, h * 0.45)], fill=(70, 70, 70, 255), width=3)
    # atom symbol
    ax, ay = w * 0.82, h * 0.30
    for ang in (0, 60, 120):
        d.arc([ax - 16, ay - 8, ax + 16, ay + 8], 0, 360, fill=(179, 39, 30, 255), width=2)
        # rotate by drawing ellipse via transform trick: second pass offset
    d.ellipse([ax - 3, ay - 3, ax + 3, ay + 3], fill=(179, 39, 30, 255))
    for dx, dy in [(-12, -6), (12, -6), (0, 8)]:
        d.ellipse([ax + dx - 2, ay + dy - 2, ax + dx + 2, ay + dy + 2],
                  fill=(27, 42, 74, 255))
    return img


def scene_washington(w, h):
    img, d = _layer(w, h)
    _sky(d, w, h, (175, 190, 205), (225, 230, 235))
    d.rectangle([0, h - 16, w, h], fill=(110, 115, 110, 255))
    # capitol dome
    d.rectangle([w * 0.30, h * 0.55, w * 0.70, h - 16], fill=(225, 222, 210, 255))
    d.pieslice([w * 0.38, h * 0.22, w * 0.62, h * 0.62], 180, 360, fill=(240, 238, 228, 255))
    d.rectangle([w * 0.49, h * 0.14, w * 0.51, h * 0.24], fill=(90, 90, 85, 255))
    for i in range(5):
        d.rectangle([w * (0.33 + i * 0.07), h * 0.62, w * (0.36 + i * 0.07), h - 16],
                    fill=(190, 186, 170, 255))
    # rising bars
    for i, bh in enumerate([10, 16, 13, 22]):
        x0 = w * (0.06 + i * 0.05)
        d.rectangle([x0, h - 16 - bh, x0 + 8, h - 16], fill=(46, 110, 92, 255))
    return img


SCENES = dict(macys=scene_macys, mumbai=scene_mumbai, gukesh=scene_gukesh,
              gaza=scene_gaza, kyiv=scene_kyiv, hormuz=scene_hormuz,
              bogor=scene_bogor, baghdad=scene_baghdad, london=scene_london,
              bangkok=scene_bangkok, cologne=scene_cologne,
              pyongyang=scene_pyongyang, washington=scene_washington)

# ---------------------------------------------------------------- layout
TITLE_PX = 62
STRIP_NUM_PX = 34


def render():
    img = Image.new("RGBA", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # top rule
    d.rectangle([0, 0, W, 5], fill=NAVY)
    d.rectangle([0, 6, W, 7], fill=GOLD)

    # ---- kicker + giant serif date title (largest text on the page)
    fk = F(SANS_B, 13)
    kicker = "THE WORLD IN ONE DAY"
    d.text(((W - tw(d, kicker, fk)) / 2, 12), kicker, font=fk, fill=GRAY)
    ft = F(SERIF, TITLE_PX)
    part1, part2 = "Thursday ", "26 November 2026"
    total_w = tw(d, part1, ft) + tw(d, part2, ft)
    x0 = (W - total_w) / 2
    d.text((x0, 28), part1, font=ft, fill=NAVY)
    d.text((x0 + tw(d, part1, ft), 28), part2, font=ft, fill=RED)
    d.line([(8, 106), (W - 8, 106)], fill=NAVY, width=2)

    # ---- strip: 6 big numbers
    sy, sh = 112, 50
    cw = (W - 16) // 6
    for i, (val, lab) in enumerate(STRIP):
        x = 8 + i * cw
        d.rectangle([x + 2, sy, x + cw - 2, sy + sh], outline=LGRAY, width=1)
        fv = F(SERIF, STRIP_NUM_PX)
        fl = F(SANS_B, 10)
        vw = tw(d, val, fv)
        d.text((x + (cw - vw) / 2, sy + 2), val, font=fv, fill=RED)
        lw = tw(d, lab, fl)
        d.text((x + (cw - lw) / 2, sy + 34), lab, font=fl, fill=NAVY)

    # ---- region bar with counts
    ry, rh = 168, 20
    tot = sum(c for _, c, _ in REGIONS)
    x = 8
    fr = F(SANS_B, 9)
    for name, cnt, col in REGIONS:
        seg_w = int((W - 16) * cnt / tot)
        d.rectangle([x, ry, x + seg_w - 1, ry + rh], fill=col + (255,))
        label = f"{name} {cnt}"
        if tw(d, label, fr) <= seg_w - 6:
            d.text((x + 3, ry + 5), label, font=fr, fill=WHITE)
        x += seg_w

    # ---- THE DAY IN UTC strip
    uy = 192
    fu = F(SANS_B, 8)
    d.text((8, uy + 3), "THE DAY IN UTC", font=fu, fill=NAVY)
    fx = F(SANS, 8)
    cx = 118
    for t, lab in UTC:
        s = f"{t} {lab}"
        w_ = tw(d, t, fu) + 3 + tw(d, lab, fx)
        d.text((cx, uy + 3), t, font=fu, fill=RED)
        d.text((cx + tw(d, t, fu) + 3, uy + 3), lab, font=fx, fill=INK)
        cx += w_ + 8
    assert cx <= W - 8, f"UTC strip overflow: ends {cx}"
    d.line([(8, 212), (W - 8, 212)], fill=LGRAY, width=1)

    # ---- heroes: 3 equal columns, art on top
    hy, hh = 216, 224
    hw = 328
    hx = [8, 348, 688]
    for hero, x in zip(HEROES, hx):
        d.rectangle([x, hy, x + hw, hy + hh], outline=NAVY, width=1)
        art_h = 100
        art = SCENES[hero["scene"]](hw - 2, art_h)
        img.paste(art, (x + 1, hy + 1), art)
        # number badge on the art (top-left), never over headline letters
        _badge(d, x + 16, hy + 16, hero["num"], 13)
        yy = hy + art_h + 6
        fk2 = F(SANS_B, 10)
        d.text((x + 8, yy), f"{hero['city']} · {hero['tag']}", font=fk2, fill=RED)
        yy += 14
        fh = F(SANS_B, 15)
        lines = wrap(d, hero["headline"], fh, hw - 16, 2)
        yy = draw_lines(d, lines, x + 8, yy, fh, NAVY, 17)
        yy += 2
        fd = F(SANS, 10)
        lines = wrap(d, hero["deck"], fd, hw - 16, 3)
        yy = draw_lines(d, lines, x + 8, yy, fd, INK, 12)
        yy += 2
        fw = F(SANS_I, 9)
        lines = wrap(d, hero["why"], fw, hw - 16, 2)
        yy = draw_lines(d, lines, x + 8, yy, fw, GRAY, 11)
        fs = F(SANS_B, 9)
        d.text((x + 8, hy + hh - 16), hero["stat"], font=fs, fill=GOLD_D)
        assert yy <= hy + hh - 18, f"hero {hero['num']} text overflows stat line"
        d.text((x + hw - 8 - tw(d, hero["source"], F(SANS_I, 8)), hy + hh - 28),
               hero["source"], font=F(SANS_I, 8), fill=GRAY)

    # ---- cards: 2 rows x 5, art ~45% of card height
    cy0, ch, cgap = 444, 130, 6
    colw = (W - 16 - 4 * cgap) // 5
    for idx, card in enumerate(CARDS):
        row, col = divmod(idx, 5)
        x = 8 + col * (colw + cgap)
        y = cy0 + row * (ch + 4)
        d.rectangle([x, y, x + colw, y + ch], outline=NAVY, width=1)
        art_h = 54
        assert art_h >= 0.40 * ch, "card art below 40% of card height"
        art = SCENES[card["scene"]](colw - 2, art_h)
        img.paste(art, (x + 1, y + 1), art)
        _badge(d, x + 13, y + 13, card["num"], 11)
        yy = y + art_h + 4
        fk2 = F(SANS_B, 9)
        d.text((x + 6, yy), f"{card['city']} · {card['tag']}", font=fk2, fill=RED)
        yy += 11
        fh = F(SANS_B, 11)
        lines = wrap(d, card["headline"], fh, colw - 12, 2)
        yy = draw_lines(d, lines, x + 6, yy, fh, NAVY, 11)
        fd = F(SANS, 8)
        lines = wrap(d, card["deck"], fd, colw - 12, 3)
        yy = draw_lines(d, lines, x + 6, yy, fd, INK, 9)
        d.text((x + 6, y + ch - 11), card["source"], font=F(SANS_I, 8), fill=GRAY)
        assert yy <= y + ch - 12, f"card {card['num']} text overflows"

    # ---- map: dotted/tan continents + numbered pins + legend
    my, mh = 712, 110
    mx, mw = 8, 660
    d.rectangle([mx, my, mx + mw, my + mh], outline=NAVY, width=1)
    d.rectangle([mx + 1, my + 1, mx + mw - 1, my + mh - 1], fill=SEA)
    lon0, lon1, lat0, lat1 = -170, 190, 75, -55

    def proj(lon, lat):
        px = mx + 1 + (lon - lon0) / (lon1 - lon0) * (mw - 2)
        py = my + 1 + (lat0 - lat) / (lat0 - lat1) * (mh - 2)
        return px, py

    for poly in CONTINENTS:
        pts = [proj(lo, la) for lo, la in poly]
        d.polygon(pts, fill=TAN)
    # dotted texture: dark dots on drawn land polygons only
    step = 6
    gx, gy = mx + 4, my + 4
    while gy < my + mh - 3:
        while gx < mx + mw - 3:
            lon = lon0 + (gx - mx - 1) / (mw - 2) * (lon1 - lon0)
            lat = lat0 - (gy - my - 1) / (mh - 2) * (lat0 - lat1)
            if any(point_in_poly(lon, lat, p) for p in CONTINENTS):
                d.point((gx, gy), fill=TAN_D)
            gx += step
        gx = mx + 4
        gy += step
    d.text((mx + 6, my + 3), "WHERE IT HAPPENED — PIN = STORY NUMBER",
           font=F(SANS_B, 9), fill=NAVY)

    def _is_tan(px, py):
        if not (mx + 1 <= px < mx + mw - 1 and my + 1 <= py < my + mh - 1):
            return False
        r, g, b = img.getpixel((int(px), int(py)))[:3]
        return abs(r - TAN[0]) <= 30 and abs(g - TAN[1]) <= 30 and abs(b - TAN[2]) <= 30

    pin_xy = {}
    for num, lon, lat, ndx, ndy, _lab in PINS:
        px, py = proj(lon, lat)
        px += ndx
        py += ndy
        # pixel check: pin must sit on tan land; spiral-search <=10px if not
        if not _is_tan(px, py):
            found = None
            for rad in range(1, 11):
                for dx in range(-rad, rad + 1):
                    for dy in range(-rad, rad + 1):
                        if max(abs(dx), abs(dy)) == rad and _is_tan(px + dx, py + dy):
                            found = (px + dx, py + dy)
                            break
                    if found:
                        break
                if found:
                    break
            assert found is not None, f"pin {num} has no tan land within 10px"
            px, py = found
        pin_xy[num] = (px, py)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED, outline=WHITE, width=1)
        fs_ = F(SANS_B, 7)
        t = str(num)
        d.text((px - tw(d, t, fs_) / 2, py - 4), t, font=fs_, fill=WHITE)
    # legend (right of map): every pin listed
    lx = 676
    d.text((lx, my + 2), "MAP KEY", font=F(SANS_B, 10), fill=NAVY)
    fl2 = F(SANS, 8)
    half = (len(PINS) + 1) // 2
    for i, (_n, _lo, _la, _dx, _dy, lab) in enumerate(PINS):
        col_i = 0 if i < half else 1
        row_i = i if i < half else i - half
        xx = lx + col_i * 172
        yy = my + 16 + row_i * 10
        assert tw(d, lab, fl2) <= 170, f"legend too wide: {lab!r}"
        d.text((xx, yy), lab, font=fl2, fill=INK)

    # ---- ALSO: 24 items, 4 columns x 6 rows, wrap max 2 lines
    ay = 828
    d.text((8, ay), "ALSO IN THE NEWS", font=F(SANS_B, 11), fill=NAVY)
    d.line([(8, ay + 14), (W - 8, ay + 14)], fill=NAVY, width=1)
    acol_w = (W - 16) // 4
    fa = F(SANS, 8)
    for i, (num, text) in enumerate(ALSO):
        col_i, row_i = divmod(i, 6)
        x = 8 + col_i * acol_w
        y = ay + 18 + row_i * 18
        full = f"{num}. {text}"
        lines = wrap(d, full, fa, acol_w - 8, 2)
        draw_lines(d, lines, x, y, fa, INK, 9)
    also_bottom = ay + 18 + 5 * 18 + 18
    assert also_bottom <= 960, f"ALSO overflows: bottom {also_bottom}"

    # ---- DATE CHECK (red border box) + HOW SURE box
    # 3 columns x 3 rows: header + 4 rows did not fit dh=44 (row 4 fell
    # outside the box onto the footer). Box is now dh=54 starting at 956,
    # after the map (712..822) and ALSO (828..952) were each shifted up.
    dy, dh = 956, 54
    assert also_bottom <= dy - 2, f"ALSO bottom {also_bottom} collides with DATE CHECK {dy}"
    d.rectangle([8, dy, 640, dy + dh], outline=RED, width=2)
    d.text((14, dy + 3), "DATE CHECK — LEFT OUT ON PURPOSE (NOT 26 NOV)",
           font=F(SANS_B, 9), fill=RED)
    fd2 = F(SANS, 8)
    for i, item in enumerate(DATECHECK):
        col_i, row_i = divmod(i, 3)
        x = 14 + col_i * 207
        y = dy + 15 + row_i * 11
        assert tw(d, "• " + item, fd2) <= 205, f"DATE CHECK too wide: {item!r}"
        bb = d.textbbox((x, y), "• " + item, font=fd2)
        assert bb[0] >= 11 and bb[1] >= dy + 3 and bb[2] <= 637 and bb[3] <= dy + dh - 3, \
            f"DATE CHECK row {i} bbox {bb} escapes box (8,{dy},640,{dy + dh})"
        d.text((x, y), "• " + item, font=fd2, fill=INK)
    d.rectangle([648, dy, W - 8, dy + dh], outline=NAVY, width=1)
    d.text((654, dy + 3), "HOW SURE ARE WE?", font=F(SANS_B, 9), fill=NAVY)
    fh2 = F(SANS, 8)
    for i, (k, v) in enumerate(HOWSURE):
        col_i, row_i = divmod(i, 2)
        x = 654 + col_i * 180
        y = dy + 15 + row_i * 11
        d.text((x, y), f"{k} = {v}", font=fh2, fill=INK)

    # ---- footer (below the DATE CHECK / HOW SURE boxes, inside 1024px)
    footer_y = 1013
    assert footer_y >= dy + dh + 2, "footer collides with DATE CHECK box"
    d.text((8, footer_y), "Sources: Reuters · AP · AFP · ONS · FIDE · KCNA · Press Information Bureau · UKMTO. All stories 26 Nov 2026 unless noted.",
           font=F(SANS, 8), fill=GRAY)
    d.text((W - 8 - tw(d, "37 STORIES · 8 REGIONS", F(SANS_B, 8)), footer_y),
           "37 STORIES · 8 REGIONS", font=F(SANS_B, 8), fill=NAVY)
    return img, pin_xy


def _badge(d, cx, cy, num, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=1)
    fs_ = F(SANS_B, 11 if r >= 13 else 9)
    t = str(num)
    d.text((cx - tw(d, t, fs_) / 2, cy - 5 if r >= 13 else cy - 4), t, font=fs_, fill=WHITE)


def check_content():
    all_text = []
    for h in HEROES:
        all_text += [h["headline"], h["deck"], h["why"], h["stat"], h["city"]]
    for c in CARDS:
        all_text += [c["headline"], c["deck"], c["city"]]
    all_text += [t for _n, t in ALSO] + DATECHECK
    all_text += [v for v, _l in STRIP] + [l for _t, l in UTC]
    blob = "\n".join(all_text)
    for bad in BANNED:
        assert bad not in blob, f"BANNED PHRASE PRESENT: {bad!r}"
    # ALSO distinct: no item repeats another story's headline core
    heads = [h["headline"].lower() for h in HEROES] + [c["headline"].lower() for c in CARDS]
    for n, t in ALSO:
        low = t.lower()
        for hd in heads:
            key = hd.split(":")[0].split("—")[0].strip()
            assert key not in low or len(key) < 12, f"ALSO {n} duplicates headline: {hd!r}"
    nums = [n for n, _t in ALSO]
    assert nums == list(range(14, 38)), "ALSO numbering must be 14..37"
    assert [c["num"] for c in CARDS] == list(range(4, 14)), "card numbering 4..13"
    assert [h["num"] for h in HEROES] == [1, 2, 3], "hero numbering 1..3"
    # pin checks: on land + pairwise separation
    for num, lon, lat, _dx, _dy, _lab in PINS:
        assert on_land(lon, lat), f"pin {num} not on land: ({lon}, {lat})"
    lon0, lon1, lat0, lat1, mw, mh = -170, 190, 75, -55, 660, 110
    pts = []
    for num, lon, lat, ndx, ndy, _lab in PINS:
        px = 8 + 1 + (lon - lon0) / (lon1 - lon0) * (mw - 2) + ndx
        py = 712 + 1 + (lat0 - lat) / (lat0 - lat1) * (mh - 2) + ndy
        pts.append((num, px, py))
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            n1, x1, y1 = pts[i]
            n2, x2, y2 = pts[j]
            dist = math.hypot(x1 - x2, y1 - y2)
            assert dist >= 12, f"pins {n1} and {n2} too close: {dist:.1f}px"
    # one pin per story: no duplicate pin numbers or legend labels
    pin_nums = [n for n, _lo, _la, _dx, _dy, _lab in PINS]
    assert len(pin_nums) == len(set(pin_nums)), "duplicate pin number"
    pin_labs = [lab for _n, _lo, _la, _dx, _dy, lab in PINS]
    assert len(pin_labs) == len(set(pin_labs)), "duplicate legend label"
    # title is the biggest text on the page
    assert TITLE_PX > STRIP_NUM_PX > 15, "title must be largest text"


def main():
    check_content()
    img, pin_xy = render()
    # final pin separation on the actually drawn positions
    nums = sorted(pin_xy)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            x1, y1 = pin_xy[nums[i]]
            x2, y2 = pin_xy[nums[j]]
            dist = math.hypot(x1 - x2, y1 - y2)
            assert dist >= 12, f"drawn pins {nums[i]} and {nums[j]} too close: {dist:.1f}px"
    img.convert("RGB").save(OUT, "PNG")
    size = os.path.getsize(OUT)
    assert size <= 1024 * 1024, f"entry.png too big: {size}"
    print(f"wrote {OUT} {size} bytes {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
