#!/usr/bin/env python3
"""Render the 4 December 2026 front page to entry.png (1024x1024).

Original layout and vector illustrations drawn with PIL only.
No photos, no network, deterministic output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/liberation"

INK = (22, 22, 22)
PAPER = (247, 243, 232)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
BLUE = (28, 78, 128)
TEAL = (16, 96, 96)
GOLD = (176, 132, 32)
GREY = (90, 88, 82)
LIGHT = (232, 226, 210)
SKY = (186, 214, 232)
SEA = (58, 110, 150)

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)

def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(d, x, y, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = fnt.size + 3
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def fit_headline(d, x, y, text, max_w, size=19, max_lines=2):
    fnt = SERIF_B(size)
    lines = wrap(text, fnt, max_w)
    while len(lines) > max_lines and size > 14:
        size -= 1
        fnt = SERIF_B(size)
        lines = wrap(text, fnt, max_w)
    return text_block(d, x, y, lines[:max_lines], fnt, leading=size + 2)

def pin(d, x, y, n, color=RED):
    r = 11
    d.ellipse([x - r, y - r, x + r, y + r], fill=color, outline=(255, 255, 255), width=2)
    t = str(n)
    f = SANS_B(12)
    d.text((x - f.getlength(t) / 2, y - 8), t, font=f, fill=(255, 255, 255))

def draw_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 205, 182))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 110, 88))
    # skyline silhouettes
    for bx, bw, bh in [(8, 34, 30), (48, 26, 42), (80, 40, 26), (126, 30, 48),
                       (162, 36, 34), (204, 28, 40), (238, 34, 28)]:
        d.rectangle([x + bx, y + h - 26 - bh, x + bx + bw, y + h - 26], fill=NAVY)
    # dome on the tallest building
    d.pieslice([x + 124, y + 2, x + 158, y + 30], 180, 360, fill=GOLD)
    d.rectangle([x + 139, y + 26, x + 143, y + 36], fill=GOLD)
    # smoke
    d.ellipse([x + 190, y + 14, x + 214, y + 34], fill=(150, 148, 140))
    d.ellipse([x + 204, y + 6, x + 224, y + 24], fill=(170, 168, 160))
    d.text((x + 10, y + h - 22), "KYIV  •  UKRAINE", font=SANS_B(10), fill=(255, 255, 255))

def draw_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    for wy in (y + h - 34, y + h - 22):
        d.arc([x + 4, wy - 8, x + 60, wy + 8], 0, 180, fill=SEA, width=3)
        d.arc([x + 90, wy - 8, x + 150, wy + 8], 0, 180, fill=SEA, width=3)
        d.arc([x + 180, wy - 8, x + 240, wy + 8], 0, 180, fill=SEA, width=3)
    d.rectangle([x, y + h - 44, x + w, y + h - 30], fill=(140, 60, 40))
    d.rectangle([x + 16, y + h - 58, x + w - 16, y + h - 44], fill=(178, 70, 46))
    d.rectangle([x + 190, y + h - 78, x + 218, y + h - 58], fill=(240, 235, 220))
    d.rectangle([x + 196, y + h - 86, x + 204, y + h - 78], fill=(60, 60, 60))
    # flame
    d.polygon([(x + 52, y + 26), (x + 66, y + 6), (x + 74, y + 22),
               (x + 86, y + 10), (x + 90, y + 30)], fill=(230, 130, 30))
    d.polygon([(x + 62, y + 30), (x + 70, y + 16), (x + 80, y + 30)], fill=(245, 200, 60))
    d.rectangle([x, y + h - 20, x + 168, y + h], fill=(40, 60, 80))
    d.text((x + 10, y + h - 17), "STRAIT OF HORMUZ", font=SANS_B(10), fill=(255, 255, 255))

def draw_train(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 222, 232))
    d.polygon([(x, y + 62), (x + 70, y + 18), (x + 150, y + 18),
               (x + 210, y + 62)], fill=(120, 140, 155))
    d.rectangle([x, y + h - 18, x + w, y + h - 14], fill=(90, 85, 75))
    d.line([x, y + h - 10, x + w, y + h - 10], fill=(60, 58, 52), width=3)
    for cx in range(8, w, 26):
        d.line([x + cx, y + h - 14, x + cx, y + h - 6], fill=(60, 58, 52), width=2)
    # armoured train
    d.rectangle([x + 18, y + 34, x + w - 18, y + h - 18], fill=(52, 92, 52))
    d.rectangle([x + 18, y + 26, x + 96, y + 34], fill=(40, 74, 40))
    d.rectangle([x + 150, y + 26, x + w - 18, y + 34], fill=(40, 74, 40))
    for wx in (34, 66, 118, 150, 182, 214):
        d.rectangle([x + wx, y + 40, x + wx + 20, y + 50], fill=(214, 226, 214))
    d.rectangle([x, y + h - 22, x + 168, y + h], fill=(60, 58, 52))
    d.text((x + 10, y + h - 20), "BEIJING  —  PYONGYANG", font=SANS_B(10), fill=(255, 255, 255))

def draw_jobs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    d.line([x + 16, y + 14, x + 16, y + h - 20], fill=NAVY, width=2)
    d.line([x + 16, y + h - 20, x + w - 10, y + h - 20], fill=NAVY, width=2)
    bars = [(34, 28), (74, 38), (114, 32), (154, 48), (194, 42)]
    for bx, bh in bars:
        d.rectangle([x + bx, y + h - 20 - bh, x + bx + 26, y + h - 20], fill=BLUE)
    d.line([x + 24, y + 44, x + w - 18, y + 26], fill=RED, width=3)
    d.polygon([(x + w - 30, y + 20), (x + w - 14, y + 26), (x + w - 28, y + 34)], fill=RED)
    d.rectangle([x + 4, y + 2, x + 216, y + 18], fill=(255, 255, 255))
    d.text((x + 10, y + 4), "US JOBS  •  FED DECIDES 9 DEC", font=SANS_B(10), fill=NAVY)

LEADS = [
    ("1  KYIV MOURNS AFTER DEADLY STRIKES",
     "Kyiv holds a Day of Mourning on Friday after three days of Russian "
     "strikes killed 13 people or more, including four at the Obolon mall. "
     "President Zelenskyy presses allies for more air defences.",
     draw_kyiv),
    ("2  TANKER FIRE CLAIMED IN HORMUZ",
     "Tehran claims more tankers hit sea mines in the Strait of Hormuz, "
     "saying one caught fire after striking a mine. Independent monitors "
     "have not verified the claim, amid a US blockade of Iranian oil.",
     draw_tanker),
    ("3  KIM RETURNS AFTER CHINA STATE VISIT",
     "Kim Jong Un returns home by armoured train at dawn after talks with "
     "Xi Jinping in Beijing and a tour of Tianjin port. His first North "
     "Korean state visit to China in 44 years, KCNA reports.",
     draw_train),
    ("4  US JOBS REPORT LOOMS OVER THE FED",
     "Markets await the November US jobs report, forecast at about 92,000 "
     "new payrolls with joblessness at 4.1%. It is the final labour read "
     "before the Federal Reserve decides on 9 December.",
     draw_jobs),
]

ALSO = [
    ("ITALY STRIKES", "General strike halts rail, transport and schools in a nationwide Friday walkout."),
    ("GONZALEZ RETURNS", "Venezuela opposition leader returns to Caracas after two years in exile in Spain."),
    ("WOOLWORTHS RULING", "Australian court finds its discounts illusory: prices rose before “Prices Dropped”."),
    ("BOLTON SENTENCED", "Ex-NSA chief John Bolton faces sentencing today, up to 5 years after his plea."),
    ("UN CONDEMNS DARFUR STRIKE", "Guterres demands accountability after a drone strike on a CARE aid house in Nyala."),
    ("CHESS: GUKESH TRAILS", "World title match in Geneva: Gukesh trails Sindarov 3–5 entering Game 9."),
]

BRIEFS = [
    ("Trump signs permitting law", "speeding energy and grid builds."),
    ("EU and France widen checks", "on about 670 Russian shadow ships."),
    ("Seoul shares open sharply higher", "on chip gains."),
    ("Bitcoin steadies near $93k", "after a quantum-warning rout."),
    ("South Korea fines 15 foreign airlines", "over airfare rules."),
    ("Trump holds phone call with Putin", "in a US–Russia thaw."),
    ("Monash IVF hacked", "patient health and bank data stolen."),
    ("NZ tapped to chair UAE talks", "to join the CPTPP trade pact."),
    ("Ex-NASA contractor admits theft", "of a $340k rover wheel."),
    ("Bangladesh urges India", "to start Ganga Water Treaty talks."),
    ("Japan faces Colombia", "in the FIFA U-17 World Cup last 16."),
    ("South Africa U-17s open", "their COSAFA Youth Games title defence."),
    ("UNEP 2026 report warns", "human progress has stalled to a new low."),
    ("Maori word ‘kaitiakitanga’", "named the world’s most beautiful word."),
    ("UNESCO backs Algeria zebra mussel", "and a Morocco sparrow rookery."),
    ("England flu admissions hit record", "3,834 patients a day in early December."),
    ("Heatwave bakes western Sydney", "past 40C."),
    ("Extreme weather to cost Europe", "112 billion euros in 2026."),
    ("Canada contains federal cyberattack", "affecting 125,000 documents."),
    ("Brazil records first quarterly contraction", "in five years."),
]

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # --- masthead ---
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=RED)
    title = "THE WORLD IN ONE DAY"
    tf = SERIF_B(52)
    d.text(((W - tf.getlength(title)) / 2, 10), title, font=tf, fill=(255, 255, 255))
    date = "FRIDAY,  4  DECEMBER  2026"
    df = SANS_B(24)
    d.text(((W - df.getlength(date)) / 2, 68), date, font=df, fill=(245, 200, 90))
    sub = "Thirty stories from six continents  —  one day's news, reported as it happened"
    sf = SANS(13)
    d.text(((W - sf.getlength(sub)) / 2, 98), sub, font=sf, fill=(210, 214, 222))

    # --- leads 2x2 ---
    margin, gap = 24, 16
    cell_w = (W - 2 * margin - gap) // 2
    cell_h = 202
    top = 134
    for i, (head, body, ill) in enumerate(LEADS):
        cx = margin + (i % 2) * (cell_w + gap)
        cy = top + (i // 2) * (cell_h + 12)
        d.rectangle([cx, cy, cx + cell_w, cy + cell_h], outline=(150, 144, 128), width=1)
        d.rectangle([cx, cy, cx + cell_w, cy + cell_h], fill=(255, 255, 255))
        d.rectangle([cx, cy, cx + cell_w, cy + cell_h], outline=(150, 144, 128), width=1)
        ill(d, cx + 8, cy + 8, cell_w - 16, 78)
        y = fit_headline(d, cx + 10, cy + 92, head, cell_w - 20, size=18)
        text_block(d, cx + 10, y + 2, wrap(body, SANS(12), cell_w - 20),
                   SANS(12), leading=15)

    # --- map strip ---
    my = 562
    d.rectangle([margin, my, W - margin, my + 128], fill=(226, 234, 240))
    d.rectangle([margin, my, W - margin, my + 128], outline=(150, 144, 128), width=1)
    d.text((margin + 10, my + 6), "WHERE THE DAY HAPPENED", font=SANS_B(12), fill=NAVY)
    # rough continents (original polygons)
    d.polygon([(70, 640), (110, 600), (170, 596), (200, 620), (180, 652), (120, 660), (84, 648)], fill=(196, 200, 170))  # N America
    d.polygon([(150, 664), (180, 662), (196, 682), (180, 686), (160, 678)], fill=(196, 200, 170))  # C America
    d.polygon([(200, 620), (230, 612), (258, 626), (250, 656), (228, 676), (208, 652)], fill=(180, 196, 160))  # S America
    d.polygon([(470, 596), (540, 588), (590, 604), (580, 636), (520, 640), (478, 622)], fill=(200, 196, 160))  # Europe
    d.polygon([(490, 644), (540, 640), (570, 664), (540, 684), (500, 672)], fill=(210, 190, 140))  # Africa
    d.polygon([(600, 596), (700, 586), (780, 600), (800, 630), (740, 646), (640, 640), (606, 620)], fill=(190, 200, 170))  # Asia
    d.polygon([(820, 656), (880, 650), (906, 664), (870, 680), (826, 672)], fill=(200, 186, 150))  # Oceania
    pins = [(528, 606, "1"), (618, 622, "2"), (742, 606, "3"), (112, 624, "4"),
            (222, 640, "5"), (862, 664, "6"), (532, 660, "7")]
    for px, py, n in pins:
        pin(d, px, py, n)
    labels = [(528, 584, "1 Kyiv"), (618, 600, "2 Hormuz"), (742, 584, "3 Beijing"),
              (112, 602, "4 Washington"), (222, 618, "5 Caracas"), (862, 642, "6 Sydney"),
              (532, 638, "7 Nyala")]
    lf = SANS_B(9)
    for lx, ly, t in labels:
        d.text((lx - lf.getlength(t) / 2, ly), t, font=lf, fill=NAVY)
    d.text((margin + 10, my + 108), "1 Kyiv   2 Hormuz   3 Beijing   4 Washington   5 Caracas   6 Sydney   7 Nyala, Darfur",
           font=SANS(10), fill=GREY)

    # --- also today ---
    ay = 702
    d.text((margin, ay), "ALSO TODAY", font=SANS_B(15), fill=RED)
    d.line([margin, ay + 20, W - margin, ay + 20], fill=RED, width=2)
    col_w = (W - 2 * margin - gap) // 2
    for i, (head, body) in enumerate(ALSO):
        cx = margin + (i % 2) * (col_w + gap)
        cy = ay + 28 + (i // 2) * 42
        d.text((cx, cy), head, font=SANS_B(12), fill=NAVY)
        text_block(d, cx, cy + 15, wrap(body, SANS(11), col_w), SANS(11), leading=13)

    # --- briefs ---
    by = 848
    d.text((margin, by), "IN BRIEF  —  THE REST OF THE DAY", font=SANS_B(13), fill=NAVY)
    d.line([margin, by + 18, W - margin, by + 18], fill=NAVY, width=2)
    bf = SANS(11)
    for i, (bold, rest) in enumerate(BRIEFS):
        cx = margin + (i % 2) * (col_w + gap)
        cy = by + 26 + (i // 2) * 12
        d.text((cx, cy), "•", font=bf, fill=RED)
        d.text((cx + 12, cy), bold + " — " + rest, font=bf, fill=INK)

    # --- footer ---
    d.line([margin, 1002, W - margin, 1002], fill=(150, 144, 128), width=1)
    foot = "Sources: Reuters, AP, BBC, Al Jazeera, KCNA, ABC, The Guardian  •  Claims labelled as claims  •  Friday, 4 December 2026"
    ff = SANS(10)
    d.text(((W - ff.getlength(foot)) / 2, 1006), foot, font=ff, fill=GREY)

    out = os.environ.get("DRAW_OUT", "entry.png")
    img.save(out, "PNG", optimize=True)
    print(out, img.size)

if __name__ == "__main__":
    main()
