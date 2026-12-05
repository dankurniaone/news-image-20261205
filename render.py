"""Render the 5 Dec 2026 world-news broadsheet to assets/entry.png.

Build-time only; the graded program (main.py) just copies the finished
image. Run: python3 render.py
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, "..", "news-image-20261205")
ASSETS = os.path.join(REPO, "assets")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
MUTED = (90, 86, 78)
RED = (176, 42, 32)
NAVY = (31, 58, 95)
RULE = (26, 26, 26)
GREEN = (30, 125, 50)
BLUE = (21, 101, 192)
AMBER_BG = (249, 199, 79)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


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


def fit_one_line(draw, text, fnt, width):
    """Truncate with ellipsis so the headline fits one line."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    while text and draw.textlength(text + "...", font=fnt) > width:
        text = text[:-1].rstrip()
    return text + "..."


def cover_crop(im, tw, th):
    """Centre-crop image to target aspect, then resize."""
    w, h = im.size
    ta = tw / th
    a = w / h
    if a > ta:
        nw = int(h * ta)
        x0 = (w - nw) // 2
        im = im.crop((x0, 0, x0 + nw, h))
    else:
        nh = int(w / ta)
        y0 = int((h - nh) * 0.35)
        im = im.crop((0, y0, w, y0 + nh))
    return im.resize((tw, th), Image.LANCZOS)


TAG_STYLE = {
    "CONFIRMED": (GREEN, (255, 255, 255)),
    "OFFICIAL": (BLUE, (255, 255, 255)),
    "REPORTED": (AMBER_BG, (26, 26, 26)),
    "CLAIM": (RED, (255, 255, 255)),
}

STORIES = [
    # (region, headline, tag) - headlines kept short, one line each
    ("N AMERICA", "Fort Hood execution set for today", "CONFIRMED"),
    ("N AMERICA", "Falcon 9 to launch NROL-132 satellites today", "OFFICIAL"),
    ("N AMERICA", "Trump defends Nvidia chief Huang after grilling", "REPORTED"),
    ("N AMERICA", "Vance meets Qatari, Emirati officials on Iran", "REPORTED"),
    ("N AMERICA", "Bitcoin slides below $50,000 on security fears", "REPORTED"),
    ("N AMERICA", "House GOP unveils tougher stock-trading ban", "REPORTED"),
    ("S AMERICA", "Exiled leader Gonzalez returns to Venezuela", "REPORTED"),
    ("W EUROPE", "Norway ousts Nobel chair, first in 125 years", "REPORTED"),
    ("W EUROPE", "Macron urges firms to keep hiring young people", "REPORTED"),
    ("W EUROPE", "Germany summons envoy over Kyiv damage", "OFFICIAL"),
    ("W EUROPE", "Chancellor confirms miners' pension move", "OFFICIAL"),
    ("W EUROPE", "Chelsea host Liverpool to open week 14", "OFFICIAL"),
    ("W EUROPE", "Vatican: nuns, friars abused by superiors", "REPORTED"),
    ("E EUROPE", "Russian strikes kill 25 in Ukraine", "REPORTED"),
    ("E EUROPE", "Russia summons UK, French envoys", "OFFICIAL"),
    ("E EUROPE", "Trump: Putin to skip Florida G20 summit", "REPORTED"),
    ("MIDDLE EAST", "Grenade wounds 3 soldiers in Lebanon", "CONFIRMED"),
    ("MIDDLE EAST", "Israel strikes armed suspects in Syria", "OFFICIAL"),
    ("MIDDLE EAST", "Winter rains flood Gaza displacement camps", "REPORTED"),
    ("MIDDLE EAST", "Syria won't pay Assad-era debts", "OFFICIAL"),
    ("MIDDLE EAST", "Bennett blocks Eisenkot path to government", "REPORTED"),
    ("MIDDLE EAST", "Eisenkot nears deal to oust Netanyahu", "REPORTED"),
    ("MIDDLE EAST", "Israel authorises pilot Gaza peacekeeper force", "OFFICIAL"),
    ("MIDDLE EAST", "UN: possible war crimes by Israel, Hezbollah", "REPORTED"),
    ("AFRICA", "UN appeals for $2.8bn for Horn of Africa", "OFFICIAL"),
    ("AFRICA", "Guinea-Bissau junta postpones elections", "REPORTED"),
    ("S ASIA", "RBI hikes repo rate 50bp to 6%", "OFFICIAL"),
    ("S ASIA", "Parliament passes women's reservation bills", "CONFIRMED"),
    ("S ASIA", "India, US continue trade talks in New Delhi", "REPORTED"),
    ("S ASIA", "Four tigers found dead in sanctuary", "REPORTED"),
    ("S ASIA", "Amarinder Singh rejoins Congress", "REPORTED"),
    ("S ASIA", "Mamata Banerjee apologises to Bengal voters", "REPORTED"),
    ("S ASIA", "Rains, snow end long dry spell in Kashmir", "REPORTED"),
    ("S ASIA", "CAT 2026 answer key released", "OFFICIAL"),
    ("S ASIA", "DRDO gets new chairman Jagannath Nayak", "OFFICIAL"),
    ("S ASIA", "Gukesh, Sindarov draw Game 9 in 41 moves", "CONFIRMED"),
    ("S ASIA", "Andhra, Baroda reach Mushtaq Ali Trophy final", "CONFIRMED"),
    ("S ASIA", "Cheetah gives birth to four cubs at Kuno", "REPORTED"),
    ("E ASIA", "Kim Jong Un concludes state visit to China", "REPORTED"),
    ("E ASIA", "China jails American researcher Min Zin", "REPORTED"),
    ("E ASIA", "Joshua Wong appeals 10-year sentence", "REPORTED"),
    ("OCEANIA", "Extreme 40C heat sweeps Australia's east coast", "REPORTED"),
    ("OCEANIA", "ASIO warns of copycat Bondi attacks", "REPORTED"),
    ("OCEANIA", "New Victorian premier unveils cabinet", "CONFIRMED"),
    ("GLOBAL", "Pentagon: China tested a space weapon", "REPORTED"),
    ("GLOBAL", "Mercury gets its first visitor in years", "REPORTED"),
    ("GLOBAL", "WMO warns El Nino could run into 2027", "OFFICIAL"),
    ("GLOBAL", "Fossil-skull study tests evolution models", "REPORTED"),
]

NUMBERS = [
    ("6%", "RBI repo rate\nafter 50bp hike"),
    ("<$50K", "Bitcoin slides\non security fears"),
    ("25", "killed in Russian\nstrikes on Ukraine"),
    ("$2.8BN", "UN appeal for\nHorn of Africa"),
    ("40C", "heat sweeps\nAustralia's east"),
    ("4", "cheetah cubs\nborn at Kuno"),
]

TIMELINE = [
    ("00:14", "Bitcoin <$50K"),
    ("00:37", "Lebanon grenade"),
    ("12:30", "Chelsea-Liverpool"),
    ("15:00", "Man Utd-Coventry"),
    ("19:00", "Fort Hood execution"),
    ("19:48", "SpaceX NROL-132"),
]

REGION_LINE = ("N AM 6  ·  S AM 1  ·  W EUR 6  ·  E EUR 3  ·  MIDEAST 8  ·  "
               "AFRICA 2  ·  S ASIA 12  ·  E ASIA 3  ·  OCEANIA 3  ·  "
               "GLOBAL 4  =  48 STORIES")

PHOTOS = [
    ("falcon9.jpg",
     "Falcon 9 on the pad at Vandenberg. SpaceX flies NROL-132 today.",
     "File photo: NASA / Bill Ingalls"),
    ("chess.jpg",
     "A world championship game in play. Gukesh and Sindarov drew Game 9 in 41 moves.",
     "File photo: 2023 championship, E. Kublashvili"),
    ("gaza-rain.jpg",
     "Flooded tents in Deir el-Balah. Winter rain swamped Gaza's camps again today.",
     "File photo: Ashraf Amra / UNRWA, 2025"),
]


def draw_tag(draw, x, y, tag):
    fnt = font(SANS_B, 9)
    bg, fg = TAG_STYLE[tag]
    w = int(draw.textlength(tag, font=fnt)) + 10
    h = 14
    draw.rounded_rectangle([x, y, x + w, y + h], radius=2, fill=bg)
    draw.text((x + 5, y + 2), tag, font=fnt, fill=fg)
    return w


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 16
    cw = W - 2 * mx

    # ---- Masthead ----
    y = 12
    d.text((mx, y), "THE WORLD IN ONE DAY", font=font(SERIF, 46), fill=INK)
    d.text((W - mx - 176, y + 14), "SATURDAY", font=font(SERIF, 20), fill=RED)
    y = 66
    d.text((mx, y), "5 DECEMBER 2026  ·  48 STORIES  ·  10 REGIONS",
           font=font(SANS_B, 15), fill=INK)
    d.text((W - mx - 318, y + 1),
           "World Soil Day · International Volunteer Day",
           font=font(SANS, 11), fill=MUTED)
    y = 90
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=3)
    d.line([(mx, y + 4), (W - mx, y + 4)], fill=RULE, width=1)

    # ---- Big-number strip ----
    y = 102
    bw = (cw - 5 * 6) // 6
    for i, (num, label) in enumerate(NUMBERS):
        x = mx + i * (bw + 6)
        d.rectangle([x, y, x + bw, y + 46], outline=(180, 175, 162), width=1)
        d.text((x + 8, y + 3), num, font=font(SANS_B, 20), fill=RED)
        for j, ln in enumerate(label.split("\n")):
            d.text((x + 8, y + 26 + j * 10), ln, font=font(SANS, 9), fill=MUTED)

    # ---- Region-count strip ----
    y = 156
    rf = font(SANS_B, 11)
    rw = d.textlength(REGION_LINE, font=rf)
    d.text(((W - rw) / 2, y), REGION_LINE, font=rf, fill=NAVY)

    # ---- UTC timeline ----
    y = 176
    d.rectangle([mx, y, W - mx, y + 24], fill=(232, 228, 216))
    d.text((mx + 8, y + 6), "UTC TIMELINE", font=font(SANS_B, 10), fill=RED)
    tx = mx + 108
    tf = font(SANS, 10)
    for t, label in TIMELINE:
        s = f"{t}  {label}"
        d.text((tx, y + 6), s, font=tf, fill=INK)
        tx += int(d.textlength(s, font=tf)) + 22

    # ---- Featured photos ----
    y = 208
    pw = (cw - 2 * 12) // 3
    ph = 110
    for i, (fname, cap, credit) in enumerate(PHOTOS):
        x = mx + i * (pw + 12)
        im = Image.open(os.path.join(ASSETS, fname)).convert("RGB")
        im = cover_crop(im, pw, ph)
        img.paste(im, (x, y))
        d.rectangle([x, y, x + pw, y + ph], outline=RULE, width=1)
        cap_lines = wrap(d, cap, font(SANS, 10), pw)
        cy = y + ph + 4
        for ln in cap_lines[:2]:
            d.text((x, cy), ln, font=font(SANS, 10), fill=INK)
            cy += 12
        d.text((x, cy), credit, font=font(SANS, 9), fill=MUTED)

    # ---- Stories, 3 columns, one line each ----
    y0 = 362
    row_h = 29
    col_w = (cw - 2 * 14) // 3
    per_col = 16
    head_f = font(SANS_B, 11)
    meta_f = font(SANS, 9)
    for col in range(3):
        x = mx + col * (col_w + 14)
        yy = y0
        for k in range(per_col):
            idx = col * per_col + k
            region, headline, tag = STORIES[idx]
            num = f"{idx + 1}."
            num_w = int(d.textlength(num, font=head_f)) + 4
            avail = col_w - num_w
            headline = fit_one_line(d, headline, head_f, avail)
            if headline.endswith("..."):
                print("TRUNCATED:", idx + 1, headline)
            d.text((x, yy), num, font=head_f, fill=RED)
            d.text((x + num_w, yy), headline, font=head_f, fill=INK)
            my = yy + 14
            d.text((x + num_w, my), region, font=meta_f, fill=MUTED)
            tag_f = font(SANS_B, 9)
            tag_w = int(d.textlength(tag, font=tag_f)) + 10
            draw_tag(d, x + col_w - tag_w, my - 1, tag)
            yy += row_h
            if k < per_col - 1:
                d.line([(x, yy - 5), (x + col_w, yy - 5)],
                       fill=(214, 209, 196), width=1)
        if col < 2:
            d.line([(x + col_w + 7, y0), (x + col_w + 7, yy - 8)],
                   fill=(214, 209, 196), width=1)
    stories_end = y0 + per_col * row_h

    # ---- Date check box ----
    y = stories_end + 8
    box_h = 106
    d.rectangle([mx, y, W - mx, y + box_h], outline=RED, width=2)
    d.text((mx + 10, y + 6), "DATE CHECK", font=font(SANS_B, 12), fill=RED)
    rule = ("Every story above happened or was first reported on 5 December 2026. "
            "Dated by first report in any time zone; US afternoon items of 4 Dec "
            "read as 5 Dec in Asia.")
    ry = y + 24
    for ln in wrap(d, rule, font(SANS, 9), cw - 20):
        d.text((mx + 10, ry), ln, font=font(SANS, 9), fill=MUTED)
        ry += 12
    left = ("LEFT OUT: Sarov nuclear-centre blast, 5 killed (Thu 3 Dec)  ·  Bolton "
            "sentenced to 6 months (Fri 4 Dec)  ·  US jobs report, 6,000 jobs cut "
            "(Fri 4 Dec)  ·  Spain's right wins 186 of 350 (Sun 29 Nov)  ·  Estonia "
            "closes Russia border (Mon 30 Nov)  ·  MLB lockout begins (Wed 3 Dec)  ·  "
            "Abby Choi verdict, life terms (Fri 4 Dec)  ·  Russian strikes killing 14 "
            "in Kyiv and Kharkiv (Wed 3 Dec).")
    right = ("NOT YET PROVEN: the exact hour the German embassy in Kyiv was "
             "damaged  ·  the exact toll of the Gaza rains  ·  whether the Fort Hood "
             "execution went ahead as scheduled  ·  the final scores of today's "
             "Premier League games.")
    ly = y + 48
    for ln in wrap(d, left, font(SANS, 10), 560):
        d.text((mx + 10, ly), ln, font=font(SANS, 10), fill=INK)
        ly += 13
    ry = y + 48
    for ln in wrap(d, right, font(SANS, 10), cw - 20 - 592):
        d.text((mx + 592, ry), ln, font=font(SANS, 10), fill=INK)
        ry += 13

    # ---- Legend + footer ----
    y = y + box_h + 10
    d.text((mx, y), "STATUS:", font=font(SANS_B, 10), fill=INK)
    lx = mx + 52
    legend1 = [
        ("CONFIRMED", "two or more primary reports"),
        ("OFFICIAL", "government or agency statement"),
    ]
    for tag, desc in legend1:
        w = draw_tag(d, lx, y - 1, tag)
        d.text((lx + w + 5, y + 1), desc, font=font(SANS, 9), fill=MUTED)
        lx += w + 5 + int(d.textlength(desc, font=font(SANS, 9))) + 24
    y += 18
    lx = mx + 52
    legend2 = [
        ("REPORTED", "single-source news report"),
        ("CLAIM", "one side's claim, unverified"),
    ]
    for tag, desc in legend2:
        w = draw_tag(d, lx, y - 1, tag)
        d.text((lx + w + 5, y + 1), desc, font=font(SANS, 9), fill=MUTED)
        lx += w + 5 + int(d.textlength(desc, font=font(SANS, 9))) + 24
    y += 20
    d.text((mx, y),
           "Sources: AP, Al Jazeera, The Hindu, USA Today, The West Australian, Wall Street Journal, "
           "UN OCHA, Reserve Bank of India, SpaceX. Photos are file photos, not from 5 Dec; see captions.",
           font=font(SANS, 9), fill=MUTED)
    y += 13
    d.text((mx, y),
           "THE WORLD IN ONE DAY · 5 DECEMBER 2026 · make.fun news-image-20261205",
           font=font(SANS_B, 9), fill=MUTED)

    out = os.path.join(ASSETS, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
