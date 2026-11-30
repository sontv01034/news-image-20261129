#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news broadsheet, 1024x1024, deterministic.

Six stories from Sunday 29 November 2026, verified against news reports of
the day: Spain's snap election, a third tanker mined in the Strait of Hormuz,
Duterte's ICC trial opening, Gaza's stabilisation-force pilot, DR Congo's
Ebola toll passing 6,000, and a magnitude 5.0 quake off Los Angeles.
Run: python3 gen_image.py [out.png]  (default: entry.png next to this file)
"""
import os
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (26, 26, 24)
MUTED = (96, 90, 78)
CARD = (255, 253, 246)
BORDER = (196, 186, 166)
RULE = (26, 26, 24)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 52)
F_DATE = font("DejaVuSans-Bold.ttf", 25)
F_KICKER = font("DejaVuSans-Bold.ttf", 16)
F_HEAD = font("DejaVuSerif-Bold.ttf", 25)
F_BODY = font("DejaVuSans.ttf", 17)
F_FOOT = font("DejaVuSans.ttf", 15)

STORIES = [
    {
        "kicker": "SPAIN  •  ELECTION",
        "color": (176, 48, 48),
        "head": "Spain turns right",
        "body": "The People's Party wins the snap election and can govern with far-right Vox — 132 seats to Vox's 52, a majority of 350. PM Pedro Sánchez concedes, ending eight years in power.",
        "icon": "ballot",
    },
    {
        "kicker": "STRAIT OF HORMUZ  •  GULF",
        "color": (26, 84, 124),
        "head": "Third tanker mined",
        "body": "Iran says a third oil tanker struck a mine in the strait on Sunday. One tanker was abandoned after an explosion 2 km off Ghanam Island.",
        "icon": "tanker",
    },
    {
        "kicker": "THE HAGUE  •  JUSTICE",
        "color": (96, 66, 130),
        "head": "Duterte on trial",
        "body": "Former Philippine president Rodrigo Duterte, 81, goes on trial at the International Criminal Court over his drug war, in which thousands were shot dead.",
        "icon": "court",
    },
    {
        "kicker": "GAZA  •  MIDDLE EAST",
        "color": (38, 110, 72),
        "head": "Stabilisation force approved",
        "body": "Israel's cabinet approves a pilot deployment of an international stabilisation force for Gaza, tasked with disarming Hamas before any rebuilding.",
        "icon": "shield",
    },
    {
        "kicker": "DR CONGO  •  HEALTH",
        "color": (168, 92, 20),
        "head": "Ebola toll passes 6,000",
        "body": "Ebola has killed 6,025 people of 12,254 recorded cases in DR Congo's worst outbreak, now more than six months old.",
        "icon": "cross",
    },
    {
        "kicker": "CALIFORNIA  •  AMERICAS",
        "color": (120, 60, 60),
        "head": "Quake off Los Angeles",
        "body": "A magnitude 5.0 earthquake strikes off the Los Angeles coast near Manhattan Beach, followed by more than 90 aftershocks.",
        "icon": "quake",
    },
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines fitting width px."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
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


def draw_ballot(d, x, y, s, c):
    # ballot box with a tick
    d.rectangle([x, y + s * 0.35, x + s, y + s], outline=c, width=4)
    d.rectangle([x + s * 0.2, y, x + s * 0.8, y + s * 0.35], fill=c)
    d.line([(x + s * 0.22, y + s * 0.62), (x + s * 0.42, y + s * 0.82),
            (x + s * 0.8, y + s * 0.42)], fill=c, width=5)


def draw_tanker(d, x, y, s, c):
    # ship hull + bridge, waves below, spiked mine above
    d.polygon([(x, y + s * 0.45), (x + s, y + s * 0.45),
               (x + s * 0.85, y + s * 0.75), (x + s * 0.15, y + s * 0.75)],
              fill=c)
    d.rectangle([x + s * 0.6, y + s * 0.18, x + s * 0.78, y + s * 0.45], fill=c)
    d.line([(x, y + s * 0.88), (x + s * 0.25, y + s * 0.8),
            (x + s * 0.5, y + s * 0.88), (x + s * 0.75, y + s * 0.8),
            (x + s, y + s * 0.88)], fill=c, width=3)
    mx, my, r = x + s * 0.2, y + s * 0.12, s * 0.09
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([(mx + dx * r, my + dy * r), (mx + dx * r * 1.8, my + dy * r * 1.8)],
               fill=c, width=3)
    d.ellipse([mx - r, my - r, mx + r, my + r], fill=c)


def draw_court(d, x, y, s, c):
    # courthouse: pediment + three columns + steps
    d.polygon([(x, y + s * 0.3), (x + s * 0.5, y), (x + s, y + s * 0.3)], fill=c)
    for i in range(3):
        cx = x + s * (0.18 + i * 0.32)
        d.rectangle([cx, y + s * 0.38, cx + s * 0.12, y + s * 0.82], fill=c)
    d.rectangle([x, y + s * 0.82, x + s, y + s * 0.9], fill=c)
    d.rectangle([x - s * 0.05, y + s * 0.9, x + s * 1.05, y + s], fill=c)


def draw_shield(d, x, y, s, c):
    d.polygon([(x + s * 0.5, y), (x + s, y + s * 0.2), (x + s, y + s * 0.55),
               (x + s * 0.5, y + s), (x, y + s * 0.55), (x, y + s * 0.2)],
              outline=c, width=4)
    d.line([(x + s * 0.3, y + s * 0.48), (x + s * 0.45, y + s * 0.65),
            (x + s * 0.75, y + s * 0.32)], fill=c, width=5)


def draw_cross(d, x, y, s, c):
    d.ellipse([x, y, x + s, y + s], outline=c, width=4)
    d.rectangle([x + s * 0.42, y + s * 0.2, x + s * 0.58, y + s * 0.8], fill=c)
    d.rectangle([x + s * 0.2, y + s * 0.42, x + s * 0.8, y + s * 0.58], fill=c)


def draw_quake(d, x, y, s, c):
    pts = [(x, y + s * 0.5), (x + s * 0.2, y + s * 0.5),
           (x + s * 0.3, y + s * 0.15), (x + s * 0.42, y + s * 0.85),
           (x + s * 0.55, y + s * 0.3), (x + s * 0.68, y + s * 0.62),
           (x + s * 0.8, y + s * 0.5), (x + s, y + s * 0.5)]
    d.line(pts, fill=c, width=4, joint="curve")
    d.line([(x, y + s * 0.92), (x + s, y + s * 0.92)], fill=c, width=3)


ICONS = {"ballot": draw_ballot, "tanker": draw_tanker, "court": draw_court,
         "shield": draw_shield, "cross": draw_cross, "quake": draw_quake}


def draw_card(d, story, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER, width=2)
    # kicker band
    d.rectangle([x + 2, y + 2, x + w - 2, y + 34], fill=story["color"])
    d.text((x + 12, y + 9), story["kicker"], font=F_KICKER, fill=(255, 255, 255))
    # icon, centred
    ICONS[story["icon"]](d, x + w // 2 - 34, y + 48, 68, story["color"])
    # headline
    ty = y + 132
    for line in wrap(d, story["head"], F_HEAD, w - 28):
        d.text((x + 14, ty), line, font=F_HEAD, fill=INK)
        ty += 30
    ty += 6
    d.line([(x + 14, ty), (x + w - 14, ty)], fill=BORDER, width=2)
    ty += 12
    for line in wrap(d, story["body"], F_BODY, w - 28):
        d.text((x + 14, ty), line, font=F_BODY, fill=(52, 50, 44))
        ty += 23


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    title = "THE WORLD IN ONE PICTURE"
    d.text(((W - d.textlength(title, font=F_TITLE)) / 2, 30),
           title, font=F_TITLE, fill=INK)
    date = "SUNDAY, 29 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=F_DATE)) / 2, 96),
           date, font=F_DATE, fill=MUTED)
    d.line([(36, 138), (W - 36, 138)], fill=RULE, width=3)
    d.line([(36, 144), (W - 36, 144)], fill=RULE, width=1)

    # 3 x 2 grid of stories
    margin, gap = 36, 16
    cw = (W - 2 * margin - 2 * gap) // 3
    ch = 392
    top = 164
    for i, story in enumerate(STORIES):
        row, col = divmod(i, 3)
        draw_card(d, story,
                  margin + col * (cw + gap), top + row * (ch + gap), cw, ch)

    # footer
    foot = "Six stories from one day — drawn by an AI agent for make.fun"
    d.text(((W - d.textlength(foot, font=F_FOOT)) / 2, 982),
           foot, font=F_FOOT, fill=MUTED)

    img.save(out, "PNG", optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
