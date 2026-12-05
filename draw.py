#!/usr/bin/env python3
"""Render the 6 December 2026 front page as a 1024x1024 PNG.

Draws a newspaper front page with 34 sourced stories dated
Sunday 6 December 2026, using Pillow only. Run: python3 draw.py
Writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
INK = (18, 18, 18)
PAPER = (250, 246, 236)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GOLD = (176, 128, 28)
TEAL = (14, 110, 110)
GREY = (110, 105, 95)
LIGHT = (232, 226, 214)
SKY = (168, 205, 225)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Wrap text to fit max_w pixels; returns list of lines."""
    out = []
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            trial = (line + " " + word).strip()
            if d.textlength(trial, font=fnt) <= max_w:
                line = trial
            else:
                if line:
                    out.append(line)
                line = word
        if line:
            out.append(line)
    return out


def para(d, x, y, text, fnt, max_w, leading, color=INK):
    lines = wrap(d, text, fnt, max_w)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def badge(d, x, y, label, color):
    f = font(SANSB, 11)
    w = d.textlength(label, font=f) + 12
    d.rounded_rectangle([x, y, x + w, y + 17], radius=3, fill=color)
    d.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def scene_frame(d, box, fill):
    d.rectangle(box, fill=fill, outline=INK, width=1)


# ---------------------------------------------------------------- scenes
def scene_mine(d, box):
    """Reko Diq copper mine: desert ridge, headframe tower, tents."""
    x0, y0, x1, y1 = box
    scene_frame(d, box, (238, 214, 170))
    d.polygon([(x0, y1), (x0 + 70, y0 + 55), (x0 + 150, y1)], fill=(196, 150, 96))
    d.polygon([(x0 + 120, y1), (x0 + 210, y0 + 70), (x0 + 300, y1)], fill=(178, 132, 84))
    d.rectangle([x0 + 40, y0 + 28, x0 + 78, y1 - 8], fill=(120, 84, 52))
    d.line([x0 + 40, y0 + 28, x0 + 59, y0 + 6], fill=(90, 60, 36), width=4)
    d.line([x0 + 78, y0 + 28, x0 + 59, y0 + 6], fill=(90, 60, 36), width=4)
    d.ellipse([x0 + 50, y0 + 2, x0 + 68, y0 + 20], outline=(90, 60, 36), width=3)
    for tx in (x0 + 150, x0 + 205, x0 + 258):
        d.polygon([(tx, y1 - 34), (tx + 22, y1 - 34), (tx + 11, y1 - 56)],
                  fill=(214, 96, 64))
    d.ellipse([x0 + 286, y0 + 8, x0 + 312, y0 + 34], fill=(240, 190, 60))
    d.polygon([(x0 + 285, y0 + 46), (x0 + 299, y0 + 22), (x0 + 313, y0 + 46)],
              fill=RED)
    d.text((x0 + 294, y0 + 27), "!", font=font(SANSB, 13),
           fill=(255, 255, 255), anchor="mm")


def scene_f1(d, box):
    """Abu Dhabi GP: red F1 car, chequered flag, floodlit track."""
    x0, y0, x1, y1 = box
    scene_frame(d, box, (16, 24, 52))
    for i in range(6):
        d.line([x0 + i * 52, y1 - 22, x0 + i * 52 + 26, y1 - 22],
               fill=(255, 255, 255), width=2)
    d.rectangle([x0 + 8, y0 + 6, x0 + 44, y0 + 34], fill=(255, 255, 255))
    for r in range(2):
        for c in range(3):
            if (r + c) % 2 == 0:
                d.rectangle([x0 + 10 + c * 11, y0 + 8 + r * 12,
                             x0 + 21 + c * 11, y0 + 20 + r * 12], fill=INK)
    d.polygon([(x0 + 44, y0 + 20), (x0 + 44, y0 + 34), (x0 + 26, y0 + 34)],
              fill=(255, 255, 255))
    d.polygon([(x0 + 60, y1 - 58), (x0 + 210, y1 - 58), (x0 + 235, y1 - 34),
               (x0 + 235, y1 - 26), (x0 + 55, y1 - 26)], fill=(200, 30, 30))
    d.polygon([(x0 + 55, y1 - 58), (x0 + 78, y1 - 58), (x0 + 62, y1 - 34)],
              fill=(200, 30, 30))
    d.ellipse([x0 + 88, y1 - 34, x0 + 122, y1], fill=INK)
    d.ellipse([x0 + 96, y1 - 26, x0 + 114, y1 - 8], fill=(90, 90, 90))
    d.ellipse([x0 + 196, y1 - 34, x0 + 230, y1], fill=INK)
    d.ellipse([x0 + 204, y1 - 26, x0 + 222, y1 - 8], fill=(90, 90, 90))
    d.text((x0 + 150, y0 + 12), "YAS MARINA", font=font(SANSB, 15),
           fill=(255, 215, 90))
    d.text((x0 + 150, y0 + 32), "FINAL RACE 2026", font=font(SANSB, 11),
           fill=(255, 255, 255))


def scene_modi(d, box):
    """DGP conference: podium, tricolour flags, hall facade."""
    x0, y0, x1, y1 = box
    scene_frame(d, box, (226, 232, 240))
    d.rectangle([x0 + 20, y0 + 40, x0 + 300, y1 - 6], fill=(210, 214, 222))
    for cx in range(x0 + 34, x0 + 300, 34):
        d.rectangle([cx, y0 + 52, cx + 12, y1 - 6], fill=(245, 245, 245))
    d.rectangle([x0 + 20, y0 + 40, x0 + 300, y0 + 52], fill=(150, 40, 40))
    for fx, col in ((x0 + 30, (255, 153, 51)), (x0 + 285, (19, 136, 8))):
        d.line([fx, y0 + 8, fx, y0 + 40], fill=(90, 60, 36), width=3)
        d.polygon([(fx, y0 + 8), (fx + 26, y0 + 15), (fx, y0 + 22)], fill=col)
    d.rectangle([x0 + 128, y1 - 62, x0 + 192, y1 - 6], fill=(120, 74, 40))
    d.ellipse([x0 + 150, y1 - 92, x0 + 170, y1 - 72], fill=(232, 190, 150))
    d.polygon([(x0 + 146, y1 - 74), (x0 + 174, y1 - 74), (x0 + 182, y1 - 58),
               (x0 + 138, y1 - 58)], fill=(40, 40, 40))
    d.text((x0 + 160, y0 + 41), "DGP CONFERENCE", font=font(SANSB, 12),
           fill=(255, 255, 255), anchor="mt")


def scene_chess(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, (240, 228, 200))
    s = 11
    ox, oy = x0 + 8, y0 + 4
    for r in range(4):
        for c in range(8):
            col = (250, 246, 236) if (r + c) % 2 == 0 else (60, 40, 24)
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                         oy + (r + 1) * s], fill=col)
    d.ellipse([ox + 2 * s + 2, oy + 1 * s + 2, ox + 3 * s - 2, oy + 2 * s - 2],
              fill=(20, 20, 20))
    d.ellipse([ox + 5 * s + 2, oy + 2 * s + 2, ox + 6 * s - 2, oy + 3 * s - 2],
              fill=(245, 245, 245), outline=INK)
    d.text((x0 + 118, y0 + 6), "5.5 - 3.5", font=font(SANSB, 14), fill=RED)


def scene_press(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, (200, 214, 232))
    d.rectangle([x0 + 30, y0 + 30, x0 + 162, y1 - 6], fill=(70, 90, 130))
    d.rectangle([x0 + 30, y0 + 30, x0 + 162, y0 + 38], fill=(40, 60, 100))
    for mx in range(x0 + 40, x0 + 155, 18):
        d.rectangle([mx, y0 + 44, mx + 10, y0 + 52], fill=(200, 210, 225))
    d.ellipse([x0 + 84, y0 + 8, x0 + 108, y0 + 32], fill=(232, 190, 150))
    d.rectangle([x0 + 78, y1 - 26, x0 + 114, y1 - 6], fill=(30, 30, 60))
    d.line([x0 + 60, y1 - 26, x0 + 78, y1 - 44], fill=INK, width=2)
    d.line([x0 + 132, y1 - 26, x0 + 114, y1 - 44], fill=INK, width=2)


def scene_henna(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, (246, 232, 210))
    d.ellipse([x0 + 66, y0 + 6, x0 + 126, y1 - 6], fill=(232, 190, 150),
              outline=(150, 60, 20), width=2)
    for i, r in enumerate((17, 12, 7)):
        d.ellipse([x0 + 96 - r, y0 + 25 - r, x0 + 96 + r, y0 + 25 + r],
                  outline=(150, 60, 20), width=2)
    d.text((x0 + 132, y0 + 12), "UNESCO", font=font(SANSB, 11), fill=(150, 60, 20))


def scene_bali(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, SKY)
    d.ellipse([x0 + 150, y0 + 4, x0 + 172, y0 + 26], fill=(255, 220, 90))
    for tx, th in ((x0 + 20, 28), (x0 + 70, 36), (x0 + 120, 30)):
        d.polygon([(tx, y1 - 6), (tx + 18, y1 - th), (tx + 36, y1 - 6)],
                  fill=(120, 60, 30))
    d.rectangle([x0 + 8, y1 - 12, x0 + 184, y1 - 6], fill=(40, 110, 70))
    d.text((x0 + 10, y0 + 4), "$194bn", font=font(SANSB, 13), fill=INK)


def scene_court(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, (232, 226, 214))
    d.polygon([(x0 + 16, y0 + 26), (x0 + 96, y0 + 6), (x0 + 176, y0 + 26)],
              fill=(150, 40, 40))
    for cx in range(x0 + 28, x0 + 170, 30):
        d.rectangle([cx, y0 + 28, cx + 12, y1 - 8], fill=(245, 240, 228),
                    outline=INK)
    d.rectangle([x0 + 16, y1 - 10, x0 + 176, y1 - 6], fill=(120, 100, 80))


def scene_storm(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, (190, 198, 210))
    for cx, cy, r in ((x0 + 50, y0 + 20, 18), (x0 + 80, y0 + 14, 21),
                      (x0 + 112, y0 + 22, 16), (x0 + 140, y0 + 16, 14)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 100, 115))
    for rx in range(x0 + 30, x0 + 170, 16):
        d.line([rx, y0 + 38, rx - 5, y0 + 48], fill=(40, 90, 180), width=3)
    d.polygon([(x0 + 130, y0 + 38), (x0 + 120, y0 + 50), (x0 + 132, y0 + 50)],
              fill=(255, 220, 60))


def scene_snooker(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, (30, 110, 60))
    d.rectangle([x0 + 10, y0 + 8, x0 + 182, y1 - 6], fill=(20, 90, 50),
                outline=(200, 170, 90), width=2)
    for bx, by, col in ((x0 + 40, y0 + 20, RED), (x0 + 70, y0 + 32, (30, 30, 30)),
                        (x0 + 105, y0 + 18, (200, 200, 200)),
                        (x0 + 140, y0 + 34, (200, 170, 40)),
                        (x0 + 90, y0 + 40, (30, 30, 30))):
        d.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=col)
    d.line([x0 + 20, y1 - 12, x0 + 150, y0 + 22], fill=(200, 170, 90), width=3)


def scene_football(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, (40, 120, 50))
    d.rectangle([x0 + 8, y0 + 20, x0 + 184, y1 - 4], fill=(70, 160, 70))
    for lx in range(x0 + 8, x0 + 185, 24):
        d.line([lx, y0 + 20, lx, y1 - 4], fill=(90, 180, 90), width=8)
    d.ellipse([x0 + 84, y0 + 24, x0 + 108, y1 - 8], outline=(255, 255, 255),
              width=2)
    d.ellipse([x0 + 90, y0 + 30, x0 + 102, y0 + 42], fill=(255, 255, 255))
    for px, py in ((x0 + 40, y0 + 30), (x0 + 150, y0 + 36)):
        d.polygon([(px, py), (px + 8, py + 14), (px - 8, py + 14)],
                  fill=(200, 30, 30) if px < x0 + 100 else (30, 60, 200))
    d.text((x0 + 96, y0 + 4), "DERBY DAY", font=font(SANSB, 11),
           fill=(255, 255, 255), anchor="mt")


def scene_airport(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, (214, 222, 232))
    d.rectangle([x0 + 20, y0 + 16, x0 + 172, y1 - 8], fill=(160, 170, 185))
    d.rectangle([x0 + 20, y0 + 16, x0 + 172, y0 + 26], fill=(90, 100, 115))
    for wx in range(x0 + 32, x0 + 165, 22):
        d.rectangle([wx, y0 + 30, wx + 12, y0 + 38], fill=(255, 220, 90))
    d.line([x0 + 8, y1 - 6, x0 + 184, y1 - 6], fill=INK, width=3)
    d.text((x0 + 96, y0 + 2), "CLOSED TODAY", font=font(SANSB, 10), fill=RED,
           anchor="mt")


def scene_palace(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, (250, 220, 150))
    for sx, sh in ((x0 + 30, 26), (x0 + 80, 34), (x0 + 130, 28)):
        d.polygon([(sx, y1 - 6), (sx + 12, y1 - sh), (sx + 24, y1 - 6)],
                  fill=(200, 150, 30))
        d.ellipse([sx + 8, y1 - sh - 8, sx + 16, y1 - sh], fill=(200, 150, 30))
    d.rectangle([x0 + 8, y1 - 12, x0 + 184, y1 - 6], fill=(120, 90, 50))
    d.text((x0 + 96, y0 + 4), "ROYAL REHEARSAL", font=font(SANSB, 10),
           fill=(120, 60, 20), anchor="mt")


def scene_drone(d, box):
    x0, y0, x1, y1 = box
    scene_frame(d, box, (120, 170, 200))
    for wy in (y1 - 22, y1 - 12):
        for wx in range(x0 + 6, x0 + 186, 26):
            d.arc([wx, wy - 6, wx + 24, wy + 6], 180, 360, fill=(255, 255, 255),
                  width=2)
    d.rectangle([x0 + 56, y0 + 22, x0 + 136, y0 + 40], fill=(90, 100, 110))
    d.rectangle([x0 + 86, y0 + 10, x0 + 106, y0 + 22], fill=(60, 70, 80))
    d.line([x0 + 56, y0 + 40, x0 + 136, y0 + 40], fill=RED, width=3)


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16  # margin

    # --- top black bar
    d.rectangle([0, 0, W, 30], fill=INK)
    d.text((M, 7), "THE SUNDAY EDITION", font=font(SANSB, 13), fill=(255, 255, 255))
    d.text((W - M, 7), "6 DECEMBER 2026  •  ALL STORIES SOURCED",
           font=font(SANSB, 11), fill=(255, 215, 90), anchor="rt")

    # --- masthead
    d.text((W // 2, 40), "THE WORLD IN ONE PAGE", font=font(SERIFB, 52),
           fill=INK, anchor="mt")
    d.text((W // 2, 100), "SUNDAY 6 DECEMBER 2026  •  34 STORIES  •  EVERY STORY NAMES ITS SOURCE",
           font=font(SANSB, 12), fill=GREY, anchor="mt")
    d.line([M, 122, W - M, 122], fill=INK, width=2)

    # --- title line
    d.text((M, 130), "6 December 2026: 34 Stories — Pakistan Mine Hostages,",
           font=font(SERIFB, 19), fill=RED)
    d.text((M, 153), "Hadjar on Pole, Modi in Tirupati",
           font=font(SERIFB, 19), fill=RED)

    # --- UTC timeline strip
    d.rectangle([M, 180, W - M, 204], fill=(24, 48, 84))
    tl = "UTC  •  00:00 Asia papers land  •  09:00 Abu Dhabi GP  •  13:00 Snooker final  •  " \
         "14:00 Chess Game 10  •  16:30 North London derby"
    d.text((W // 2, 188), tl, font=font(SANSB, 10), fill=(255, 255, 255),
           anchor="mt")

    # --- big numbers row
    nums = [("34", "STORIES"), ("30", "HOSTAGES HELD"), ("$194bn", "BALI PIPELINE"),
            ("£312,500", "SNOOKER PRIZE"), ("5.5–3.5", "CHESS LEAD")]
    cw = (W - 2 * M) // 5
    y = 212
    for i, (n, lab) in enumerate(nums):
        x = M + i * cw
        d.text((x + cw // 2, y), n, font=font(SERIFB, 24), fill=INK, anchor="mt")
        d.text((x + cw // 2, y + 30), lab, font=font(SANSB, 9), fill=GREY, anchor="mt")
        if i:
            d.line([x, y + 4, x, y + 40], fill=LIGHT, width=1)
    d.line([M, 258, W - M, 258], fill=INK, width=1)

    # --- region strip
    regs = [("ASIA-PACIFIC", 14, (200, 60, 40)), ("EUROPE", 8, (40, 90, 160)),
            ("N. AMERICA", 6, (30, 120, 70)), ("MIDDLE EAST", 3, (160, 120, 20)),
            ("AFRICA", 3, (120, 60, 140))]
    y = 266
    x = M
    d.text((x, y + 2), "WHERE THE NEWS IS:", font=font(SANSB, 10), fill=GREY)
    x += 132
    rf = font(SANSB, 10)
    for name, n, col in regs:
        label = f"{name} {n}"
        w = int(d.textlength(label, font=rf)) + 16
        d.rectangle([x, y, x + w, y + 18], fill=col)
        d.text((x + w // 2, y + 3), label, font=rf,
               fill=(255, 255, 255), anchor="mt")
        x += w + 8

    # --- three leads
    leads = [
        ("ONGOING", RED, scene_mine,
         "HOSTAGES HELD AT PAKISTAN COPPER MINE",
         "Militants stormed the Reko Diq mine in Balochistan, killing five "
         "and seizing about 30 staff, including Australians. Talks to free "
         "them are under way.",
         "BBC / WH News — 6 Dec 2026"),
        ("REPORTED", BLUE, scene_f1,
         "HADJAR ON POLE FOR SEASON FINALE",
         "Isack Hadjar took his first F1 pole at Yas Marina, beating new "
         "world champion Kimi Antonelli by 0.117s. The Abu Dhabi Grand Prix "
         "closes the season today.",
         "Reuters — 6 Dec 2026"),
        ("REPORTED", TEAL, scene_modi,
         "MODI AT POLICE CHIEFS' MEET IN TIRUPATI",
         "PM Narendra Modi attended the 61st conference of police chiefs at "
         "IISER Tirupati, Andhra Pradesh, as India weighs new security and "
         "policing priorities.",
         "Daily Jagran — 6 Dec 2026"),
    ]
    lw = (W - 2 * M - 2 * 10) // 3
    y0 = 296
    for i, (blab, bcol, scene, head, body, src) in enumerate(leads):
        x = M + i * (lw + 10)
        d.rectangle([x, y0, x + lw, y0 + 218], outline=INK, width=1)
        d.rectangle([x, y0, x + lw, y0 + 22], fill=INK)
        d.text((x + 8, y0 + 4), f"LEAD {i + 1}", font=font(SANSB, 11),
               fill=(255, 215, 90))
        badge(d, x + lw - 82, y0 + 3, blab, bcol)
        scene(d, (x + 6, y0 + 28, x + lw - 6, y0 + 118))
        yy = para(d, x + 8, y0 + 124, head, font(SERIFB, 15), lw - 16, 18)
        para(d, x + 8, yy + 2, body, font(SANS, 11), lw - 16, 14)
        d.text((x + 8, y0 + 202), src, font=font(SANSB, 9), fill=GREY)

    # --- mid grid: 10 small illustrated stories
    mids = [
        ("REPORTED", BLUE, scene_chess, "CHESS: GAME 10 TODAY",
         "Sindarov leads Gukesh 5.5–3.5 after a wild Game 9 draw.",
         "Chess.com — 6 Dec 2026"),
        ("REPORTED", BLUE, scene_press, "WALTZ TO BE PRESS SECRETARY",
         "UN ambassador takes the White House press job on 1 Jan.",
         "Daily Jagran — 6 Dec 2026"),
        ("REPORTED", TEAL, scene_henna, "HENNA JOINS UNESCO LIST",
         "Henna recognised as heritage; India's total reaches 17.",
         "Daily Jagran — 6 Dec 2026"),
        ("REPORTED", TEAL, scene_bali, "INDONESIA PITCHES $194bn",
         "New Asia Forum shows a $194bn pipeline to investors.",
         "Daily Jagran — 6 Dec 2026"),
        ("REPORTED", BLUE, scene_court, "TOP COURT TO HEAR POLL CASE",
         "Five-judge bench hears pleas on 2023 CEC law on 8 Dec.",
         "Hindustan Times — 6 Dec 2026"),
        ("ONGOING", RED, scene_storm, "LA BRACES FOR WINTER STORM",
         "Life-threatening rain and flash floods threaten LA.",
         "AP — 6 Dec 2026"),
        ("REPORTED", GOLD, scene_snooker, "SNOOKER FINAL TODAY",
         "UK Championship final in York; winner takes £312,500.",
         "BBC Sport — 6 Dec 2026"),
        ("REPORTED", GOLD, scene_football, "DERBY DAY IN ENGLAND",
         "Newcastle v Sunderland; Spurs host Arsenal later.",
         "BBC Radio 5 Live — 6 Dec 2026"),
        ("REPORTED", GREY, scene_airport, "AIRPORT STATION SHUT TODAY",
         "Station closes for a £115m upgrade; trains back Monday.",
         "Network Rail — 6 Dec 2026"),
        ("REPORTED", GOLD, scene_palace, "BANGKOK PALACE SHUT TODAY",
         "Grand Palace shut for royal cremation rehearsal today.",
         "Thai Government — 6 Dec 2026"),
    ]
    mw = (W - 2 * M - 4 * 8) // 5
    mh = 122
    gy = 522
    for i, (blab, bcol, scene, head, body, src) in enumerate(mids):
        r, c = divmod(i, 5)
        x = M + c * (mw + 8)
        yy = gy + r * (mh + 8)
        d.rectangle([x, yy, x + mw, yy + mh], outline=INK, width=1)
        scene(d, (x + 4, yy + 4, x + mw - 4, yy + 54))
        badge(d, x + 6, yy + 58, blab, bcol)
        d.text((x + 5, yy + 78), head, font=font(SANSB, 10), fill=INK)
        para(d, x + 5, yy + 91, body, font(SANS, 9), mw - 10, 11)
        d.text((x + 5, yy + mh - 11), src, font=font(SANS, 8), fill=GREY)

    # --- dotted world map with pins
    my = 782
    d.rectangle([M, my, W - M, my + 74], outline=INK, width=1, fill=(238, 240, 244))
    d.text((M + 8, my + 4), "WHERE IT HAPPENED — 6 DEC 2026",
           font=font(SANSB, 10), fill=INK)
    world = [
        "          xxxxx                     xxxxxxxxxxxxxxxxxxxxxxxxxx",
        "   xxxxx  xxxxxxx   xxxxx           xxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        "  xxxxxxx  xxxxx   xxxxxxx  xxxx     xxxxxxxxxxxxxxxxxxxxxxxxxxx",
        "   xxxxx    xxx   xxxxxxxxx  xxxx     xxxxxxxxxxxxxxxxxxxxxxxxx",
        "    xxx            xxxxxxxx   xx      xxxxxxx xxxxxxxxxxxxxxxx",
        "     x              xxxxxx           xxxxx    xxxxxxxxxxxxx",
        "                     xxxx   x         xxx       xxxxxxxxxxx",
        "                      xx   xxx        xx         xxxxxxxxx",
        "                           xxxx      x           xxxxxxx",
        "                            xxx      x            xxxxx",
        "                            xx                    xxx",
        "                            x                     x",
    ]
    ox, oy = M + 30, my + 18
    step = 13
    for r, row in enumerate(world):
        for c, ch in enumerate(row):
            if ch == "x":
                d.ellipse([ox + c * step, oy + r * 4.6,
                           ox + c * step + 3, oy + r * 4.6 + 3], fill=(90, 110, 140))
    pins = [(1, 668, 800), (2, 640, 806), (3, 700, 812), (4, 505, 794),
            (5, 130, 806), (6, 490, 788)]
    for n, px, py in pins:
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=2)
        d.text((px, py), str(n), font=font(SANSB, 10), fill=(255, 255, 255), anchor="mm")
    d.text((M + 640, my + 54), "1 Balochistan  2 Abu Dhabi  3 Tirupati",
           font=font(SANS, 9), fill=INK)
    d.text((M + 640, my + 65), "4 Geneva  5 Los Angeles  6 London",
           font=font(SANS, 9), fill=INK)

    # --- ALSO list
    ay = 864
    d.text((M, ay), "ALSO TODAY — 6 DECEMBER 2026", font=font(SERIFB, 14), fill=INK)
    d.line([M, ay + 20, W - M, ay + 20], fill=INK, width=1)
    also = [
        "14  Gambia: Barrow seeks third term — France 24",
        "15  Trump invites Tinubu and Ruto to G20 in Miami — ThisDay",
        "16  Nepal revises August flood toll sharply upwards — AP",
        "17  UN: humans must keep control of nuclear arms — AP",
        "18  Vatican report: abuse by superiors — AP",
        "19  India and Angola sign seven MoUs — Daily Jagran",
        "20  Modi to visit Canada on 11–12 Dec — Daily Jagran",
        "21  KL Rahul named India ODI vice-captain — Daily Jagran",
        "22  BBL opener brings colour to Chepauk — Daily Jagran",
        "23  Andhra reach maiden SMAT final — Daily Jagran",
        "24  Sheoran wins shooting gold in Pune — Daily Jagran",
        "25  India 52nd in governance index — Daily Jagran",
        "26  Memphis Art Museum opens today — Travel and Tour World",
        "27  Oil tanker catches fire off Fujairah — Middle East Eye",
        "28  All survive police helicopter crash in Lamu — The Age",
        "29  Estonia's Russia border stays shut — BBC",
        "30  SpiceJet flights uncertain amid cash strain — Daily Jagran",
        "31  Girl who died crossing Channel was 11, Turkish — BBC",
        "32  Nvidia tightens AI-chip export checks — Reuters",
        "33  Anthropic delays its next AI model six weeks — AP",
        "34  Burnham: welfare-department hack was AI-enabled — BBC",
    ]
    # 21 ALSO items, numbered 14..34; 3 leads + 10 mid + 21 = 34 stories.
    colw = (W - 2 * M) // 3
    f = font(SANS, 10)
    for i, item in enumerate(also):
        col, row = divmod(i, 7)
        x = M + col * colw
        y = ay + 26 + row * 12
        txt = item
        while d.textlength(txt, font=f) > colw - 8 and len(txt) > 20:
            txt = txt[:-4] + "…"
        d.text((x, y), txt, font=f, fill=INK)

    # --- footer: date check + sources
    fy = 978
    d.line([M, fy, W - M, fy], fill=INK, width=1)
    d.text((M, fy + 5),
           "DATE CHECK — left out, first reported on other days: Fujian tunnel fire, 26 dead (5 Dec)  •  "
           "US F-16 down near Hormuz (5 Dec)  •  Zelensky ceasefire offer (5 Dec)  •  Bolton sentenced (5 Dec)",
           font=font(SANS, 9), fill=GREY)
    d.text((M, fy + 17),
           "Nvidia delays 10-Q filing (5 Dec)  •  Kim–Xi Beijing talks (2 Dec)  •  Spain election, PP win (30 Nov)  •  "
           "Cuba leaflet plane (4 Dec)  •  Mike Love obituary (29 Nov).",
           font=font(SANS, 9), fill=GREY)
    d.text((M, fy + 32),
           "Page closed 18:30 UTC, 5 Dec — stories as reported by then; 6 Dec in Asia-Pacific. Sources named on every story.",
           font=font(SANSB, 9), fill=INK)
    d.text((W - M, fy + 32), "THE WORLD IN ONE PAGE",
           font=font(SANSB, 9), fill=GREY, anchor="rt")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
