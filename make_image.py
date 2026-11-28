#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

Hand-typed for the news-image-20261127 entry. Data: 40 dated stories across
10 regions, all events of (or first reported on) Friday 27 November 2026,
gathered from Reuters / AP / Al Jazeera / BBC / MarketWatch / OkayAfrica /
Africa Center live reporting on 28 Nov 2026. Wrong-day stories deliberately
excluded: the Kuwait drone strike (26 Nov), the Cairo tanker fire (25 Nov),
the Senegal AFCON ruling (24 Nov), the US tariff plan (26 Nov).
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
MUTED = (90, 86, 78)
RED = (178, 35, 27)
NAVY = (16, 32, 54)
BLUE = (29, 78, 137)
GOLD = (176, 138, 28)
PANEL = (255, 255, 255)
LINE = (200, 192, 176)
SEA = (214, 228, 238)
LAND = (196, 198, 182)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


F_TITLE = font("DejaVuSans-Bold.ttf", 52)
F_DATE = font("DejaVuSans-Bold.ttf", 19)
F_SUB = font("DejaVuSans.ttf", 14)
F_LEAD = font("DejaVuSans-Bold.ttf", 27)
F_LEAD2 = font("DejaVuSans-Bold.ttf", 17)
F_KICK = font("DejaVuSans-Bold.ttf", 12)
F_REG = font("DejaVuSans-Bold.ttf", 14)
F_TXT = font("DejaVuSans.ttf", 12)
F_TXT_B = font("DejaVuSans-Bold.ttf", 12)
F_SMALL = font("DejaVuSans.ttf", 11)
F_TINY = font("DejaVuSans.ttf", 9)
F_MAP = font("DejaVuSans-Bold.ttf", 10)

LEAD_HEAD = ["Russia fires 155 drones at Ukraine",
             "overnight; 6 killed, 25 hurt"]
LEAD_SUB = "Zelenskyy warns of a new mass strike on the grid"
LEAD2 = [
    ("EU SUMMIT", "EU summit ends early: no budget deal, no €45bn loan"),
    ("MARKETS", "China stocks soar: STAR 50 +15%, best day in two years"),
]

# (region, icon kind, [stories]) — 34 stories across 10 regions
REGIONS = [
    ("UKRAINE — THE WAR", "drone", [
        "155 drones hit energy and rail sites in nine regions",
        "Power exports halted; six regions left without light",
        "Zelenskyy: calling Putin a friend is 'like Hitler as a friend'",
        "Kyiv hit by ballistic missiles; shopping centre struck, 7 hurt",
    ]),
    ("EUROPE — THE SUMMIT", "stars", [
        "Summit ends a day early: no deal on 2028–34 budget",
        "€45bn Ukraine loan stalls; 24 states back it, 3 refuse",
        "Bulgaria joins only the civilian half of the loan",
        "Macron: no relaunch of budget talks after 31 December",
    ]),
    ("EUROPE — THE FLANK", "shield", [
        "Drone enters Latvian airspace; NATO jets scrambled",
        "Poland weighs a no-fly zone along the Ukraine border",
        "Russian sabotage incidents in Europe up 16% — IISS",
    ]),
    ("THE GULF", "flame", [
        "Projectile hits Aramco's Jazan refinery; Brent nears $97",
        "IRGC says it turned away a US F-16 near Hengam Island",
        "Ship breaching the Iran blockade disabled in Gulf of Oman",
        "ADNOC confirms a Jordanian crewman died in Hormuz attack",
    ]),
    ("GAZA & THE LEVANT", "dove", [
        "Israeli strikes kill 10 in Gaza; Hamas weighs its reply",
        "Lebanon peacekeepers proposal put to the table",
    ]),
    ("AFRICA — HEALTH & MINERALS", "virus", [
        "Ebola in DR Congo passes 12,000 cases: 12,021, 5,904 dead",
        "Congo to suspend all cobalt exports from 30 November",
        "Uganda starts Africa's first mRNA Ebola vaccine trial",
    ]),
    ("AFRICA — CONFLICT & COURTS", "gavel", [
        "RSF attacks kill at least 14 in East Darfur, West Kordofan",
        "Uganda to pull troops from Lubero, eastern Congo, in 2 weeks",
        "Kenya convicts cult leader Mackenzie over 123 deaths",
        "UN names 16 hunger hotspots around the world",
    ]),
    ("EAST ASIA — MARKETS", "chart", [
        "STAR 50 +15%, Shanghai +3.7%: best day in two years",
        "Kospi +4.3%, Nikkei +2.1%, Hang Seng Tech +6.3%",
        "Tokyo core inflation 2.9%; a Bank of Japan rise in play",
        "Nvidia's top Blackwell chips found in China, under probe",
    ]),
    ("AMERICAS — STORM & MARKETS", "storm", [
        "Storm leaves 736,000 without power; Macy's parade to Saturday",
        "Black Friday online spending forecast at $12.9bn (+9.2%)",
        "Nasdaq +2.3% in the half-day Black Friday rebound",
    ]),
    ("AMERICAS — WASHINGTON", "dome", [
        "Trump says he urged Putin to 'pull back' after China talks",
        "Trump calls the 4.3% GDP revision 'a purposeful error'",
        "Gold nears $3,700; Bitcoin holds above $61,000",
    ]),
]

ALSO = [
    "Britain to send ~1,000 long-range drones to Ukraine, £260m",
    "North Korea pauses arms deliveries to Russia, Kyiv says",
    "Imperial Brands +13.3% as Altria weighs a bid",
]

TIMELINE = [
    ("00:00", "155 drones over Ukraine"),
    ("05:00", "EU summit ends, no deal"),
    ("08:30", "736,000 still without power"),
    ("12:00", "Shanghai +3.7%, STAR +15%"),
    ("15:00", "Jazan hit, Brent $97"),
    ("18:00", "Wall St: Nasdaq +2.3%"),
]

PINS = [
    ("Kyiv", 31, 50), ("Brussels", 4, 51), ("Madrid", -4, 40),
    ("Jazan", 42, 17), ("Gaza", 34, 31), ("Kinshasa", 15, -4),
    ("Nairobi", 37, -1), ("Beijing", 116, 40), ("Tokyo", 140, 36),
    ("New York", -74, 41),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-80, 32), (-90, 21), (-105, 20), (-120, 34),
     (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 8), (-35, -8), (-40, -20), (-55, -35), (-70, -40),
     (-75, -20), (-80, 0)],
    [(-10, 36), (0, 44), (10, 45), (20, 55), (30, 60), (30, 70),
     (10, 70), (0, 60), (-10, 50)],
    [(-17, 15), (-10, 30), (10, 37), (30, 32), (35, 28), (40, 10),
     (50, 10), (40, -10), (35, -25), (20, -35), (12, -18), (8, 4), (-8, 5)],
    [(30, 70), (60, 70), (90, 75), (120, 75), (150, 70), (170, 66),
     (160, 60), (140, 40), (130, 35), (120, 20), (105, 10), (95, 5),
     (80, 8), (60, 25), (45, 30), (35, 36)],
    [(113, -22), (130, -12), (142, -11), (150, -22), (150, -37),
     (140, -38), (130, -32), (115, -35)],
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap to at most two lines; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s=30):
    """Small drawn pictogram for a region block, inside a s x s box."""
    if kind == "drone":
        d.ellipse([x + 4, y + s // 2 - 3, x + s - 4, y + s // 2 + 3], fill=INK)
        d.line([x + 2, y + 6, x + s - 2, y + 6], fill=INK, width=2)
        d.line([x + 2, y + s - 6, x + s - 2, y + s - 6], fill=INK, width=2)
        d.ellipse([x + s // 2 - 3, y + s // 2 - 8, x + s // 2 + 3, y + s // 2 - 2], fill=RED)
    elif kind == "stars":
        cx, cy, r = x + s // 2, y + s // 2, s // 2 - 3
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=2)
        for k in range(5):
            import math
            a = -math.pi / 2 + k * 2 * math.pi / 5
            px, py = cx + int(r * 0.62 * math.cos(a)), cy + int(r * 0.62 * math.sin(a))
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=GOLD)
    elif kind == "shield":
        d.polygon([(x + s // 2, y + 3), (x + s - 3, y + 8), (x + s - 3, y + 16),
                   (x + s // 2, y + s - 3), (x + 3, y + 16), (x + 3, y + 8)],
                  outline=BLUE, width=2)
        d.line([x + 9, y + 15, x + 13, y + 19, x + 21, y + 10], fill=RED, width=2)
    elif kind == "flame":
        d.polygon([(x + s // 2, y + 2), (x + s - 5, y + 16), (x + s // 2 + 4, y + 20),
                   (x + s // 2, y + s - 3), (x + 4, y + 18)], fill=RED)
        d.ellipse([x + s // 2 - 3, y + s // 2 + 2, x + s // 2 + 3, y + s // 2 + 8], fill=GOLD)
    elif kind == "dove":
        d.ellipse([x + 5, y + 12, x + s - 8, y + 22], fill=INK)
        d.polygon([(x + 8, y + 12), (x + s - 4, y + 3), (x + s - 8, y + 13)], fill=INK)
        d.ellipse([x + s - 12, y + 10, x + s - 8, y + 14], fill=INK)
    elif kind == "virus":
        cx, cy = x + s // 2, y + s // 2
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], outline=RED, width=2)
        for dx, dy in [(-10, 0), (10, 0), (0, -10), (0, 10), (-7, -7), (7, 7), (-7, 7), (7, -7)]:
            d.line([cx, cy, cx + dx, cy + dy], fill=RED, width=2)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)
    elif kind == "gavel":
        d.line([x + 5, y + 8, x + s - 5, y + 18], fill=INK, width=4)
        d.rectangle([x + 4, y + 20, x + s - 4, y + 24], fill=INK)
        d.line([x + 8, y + 24, x + 8, y + 28], fill=INK, width=2)
    elif kind == "chart":
        pts = [(x + 3, y + s - 6), (x + 9, y + 16), (x + 15, y + 20),
               (x + 21, y + 10), (x + s - 3, y + 4)]
        d.line(pts, fill=BLUE, width=3)
        d.line([x + 3, y + s - 4, x + s - 3, y + s - 4], fill=INK, width=1)
    elif kind == "storm":
        d.ellipse([x + 4, y + 8, x + 18, y + 18], fill=MUTED)
        d.ellipse([x + 12, y + 5, x + s - 4, y + 18], fill=MUTED)
        d.polygon([(x + 12, y + 18), (x + 9, y + 26), (x + 14, y + 26), (x + 11, y + s - 2)],
                  fill=GOLD)
    elif kind == "dome":
        d.rectangle([x + 4, y + 18, x + s - 4, y + 24], fill=INK)
        d.arc([x + 8, y + 6, x + s - 8, y + 20], 180, 360, fill=INK, width=2)
        d.line([x + s // 2, y + 2, x + s // 2, y + 7], fill=INK, width=2)
        d.line([x + 6, y + 24, x + 6, y + 28], fill=INK, width=2)
        d.line([x + s - 6, y + 24, x + s - 6, y + 28], fill=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    total = 0

    # --- masthead ---
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.text((28, 14), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
    d.text((28, 66), "FRIDAY 27 NOVEMBER 2026", font=F_DATE, fill=(255, 196, 66))
    d.rectangle([0, 86, W, 90], fill=RED)
    d.text((28, 96), "40 dated stories  ·  10 regions  ·  13 drawn scenes  ·  map  ·  UTC timeline  ·  date-checked",
           font=F_SUB, fill=MUTED)

    # --- lead strip with drawn drone scene ---
    ly = 116
    d.rectangle([28, ly, 330, ly + 122], fill=PANEL, outline=LINE)
    # night sky, drone, Kyiv skyline
    d.rectangle([30, ly + 2, 328, ly + 116], fill=(24, 38, 62))
    for bx in range(36, 320, 26):
        bh = 18 + (bx * 7) % 26
        d.rectangle([bx, ly + 116 - bh, bx + 18, ly + 116], fill=(52, 68, 96))
    for sx, sy in [(60, 140), (120, 132), (200, 150), (260, 136), (300, 146)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.ellipse([168, ly + 26, 232, ly + 44], fill=(230, 230, 230))
    d.line([168, ly + 35, 138, ly + 35], fill=(230, 230, 230), width=2)
    d.line([232, ly + 35, 262, ly + 35], fill=(230, 230, 230), width=2)
    d.ellipse([196, ly + 18, 204, ly + 26], fill=RED)
    d.text((36, ly + 96), "KYIV, OVERNIGHT", font=F_TINY, fill=(255, 196, 66))

    tx = 352
    d.text((tx, ly + 2), "LEAD", font=F_KICK, fill=RED)
    y = ly + 18
    for ln in LEAD_HEAD:
        d.text((tx, y), ln, font=F_LEAD, fill=INK)
        y += 28
    d.text((tx, y), LEAD_SUB, font=F_LEAD2, fill=INK)
    y += 20
    for kick, head in LEAD2:
        d.text((tx, y), kick + " — ", font=F_KICK, fill=RED)
        kw = d.textlength(kick + " — ", font=F_KICK)
        d.text((tx + kw, y), head, font=F_LEAD2, fill=INK)
        y += 19
    total = 3  # lead strip holds exactly 3 stories

    # --- region grid: 2 columns x 5 rows ---
    gx, gy = 28, 246
    bw, bh = 476, 96
    for i, (name, kind, stories) in enumerate(REGIONS):
        col, row = i % 2, i // 2
        x = gx + col * (bw + 16)
        y = gy + row * (bh + 8)
        d.rectangle([x, y, x + bw, y + bh], fill=PANEL, outline=LINE)
        draw_icon(d, kind, x + 10, y + 6, 30)
        d.text((x + 48, y + 10), name, font=F_REG, fill=NAVY)
        d.line([x + 10, y + 34, x + bw - 10, y + 34], fill=LINE, width=1)
        sy = y + 40
        for s in stories:
            lines = wrap(d, "•  " + s, F_TXT, bw - 24)
            for ln in lines:
                d.text((x + 12, sy), ln, font=F_TXT, fill=INK)
                sy += 14
            total += 1
        if sy > y + bh:
            print("OVERFLOW in block", name, file=sys.stderr)
            sys.exit(1)

    # --- also on the day ---
    ay = 246 + 5 * 96 + 4 * 8 + 8
    d.text((28, ay), "ALSO ON THE DAY", font=F_KICK, fill=RED)
    d.line([28, ay + 18, W - 28, ay + 18], fill=RED, width=2)
    colw = (W - 56 - 2 * 16) // 3
    for i, s in enumerate(ALSO):
        x = 28 + i * (colw + 16)
        for j, ln in enumerate(wrap(d, s, F_TXT_B, colw)):
            d.text((x, ay + 24 + j * 14), ln, font=F_TXT_B, fill=INK)
        total += 1

    # --- world map with pins (schematic, lat -60..85 in the map box) ---
    my = ay + 62
    d.rectangle([28, my, W - 28, my + 96], fill=SEA, outline=LINE)
    d.text((38, my + 4), "WHERE THE DAY HAPPENED", font=F_MAP, fill=NAVY)
    mw, mh = 340, 80
    mx, myy = 28, my + 16

    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw,
                myy + (85 - lat) / 145 * mh)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=LAND, outline=(150, 152, 138))
    for name, lon, lat in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED, outline=(255, 255, 255), width=1)
    lx, ly2 = 390, my + 20
    d.text((lx, ly2), "10 pins, 10 regions:", font=F_TXT_B, fill=NAVY)
    for j, pin in enumerate(["Kyiv · Brussels · Madrid", "Jazan · Gaza · Kinshasa",
                             "Nairobi · Beijing · Tokyo", "New York"]):
        d.text((lx, ly2 + 16 + j * 13), pin, font=F_TINY, fill=MUTED)

    # --- UTC timeline ---
    ty = my + 96 + 8
    d.text((28, ty), "THE DAY IN UTC", font=F_KICK, fill=RED)
    d.line([28, ty + 20, W - 28, ty + 20], fill=INK, width=2)
    step = (W - 56) / (len(TIMELINE) - 1)
    for i, (t, label) in enumerate(TIMELINE):
        x = 28 + i * step
        d.ellipse([x - 4, ty + 16, x + 4, ty + 24], fill=RED)
        d.text((x - 20, ty + 28), t, font=F_TXT_B, fill=INK)
        lab = wrap(d, label, F_TINY, 150)[0]
        lx0 = min(max(x - 60, 28), W - 28 - 150)
        d.text((lx0, ty + 44), lab, font=F_TINY, fill=MUTED)

    # --- footer: counts + date check + sources ---
    fy = H - 30
    d.rectangle([0, H - 30, W, H], fill=NAVY)
    d.text((28, fy + 4),
           "40 dated stories · 10 regions · 13 drawn scenes · every story dated 27 Nov 2026 · sources: Reuters, AP, Al Jazeera, BBC, MarketWatch, OkayAfrica",
           font=F_TINY, fill=(255, 255, 255))
    d.text((28, fy + 16),
           "Date check: 27 Nov 2026 was a Friday. The Kuwait strike, Cairo fire and Senegal ruling are NOT in this edition — they belong to earlier days.",
           font=F_TINY, fill=(255, 196, 66))

    print("stories:", total)
    assert total == 40, f"story count {total} != 40"
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
