#!/usr/bin/env python3
"""Draw the front page for Thursday 3 December 2026 as a 1024x1024 PNG.

Everything is fixed: same text, same fonts, same geometry, so running this
script twice produces a byte-identical entry.png.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 48
CONTENT_W = W - 2 * MARGIN

CREAM = (248, 244, 236)
INK = (18, 18, 18)
RED = (185, 28, 28)
BLUE = (30, 58, 95)
GREY = (154, 145, 126)
GOLD = (138, 122, 92)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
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


def draw_wrapped(draw, text, fnt, x, y, width, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.35)
    lines = wrap(draw, text, fnt, width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, text, fnt, y, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + int(fnt.size * 1.2)


def rule(draw, y, x0=MARGIN, x1=W - MARGIN, width=1, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)
    return y + width


def kicker(draw, text, y, x=MARGIN, size=15):
    fnt = font(SANS_B, size)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + int(size * 1.5)


def headline(draw, text, y, x, width, size=30):
    fnt = font(SERIF_B, size)
    return draw_wrapped(draw, text, fnt, x, y, width, leading=int(size * 1.15))


def body(draw, text, y, x, width, size=16):
    fnt = font(SERIF, size)
    return draw_wrapped(draw, text, fnt, x, y, width, leading=int(size * 1.45))


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    y = 28
    # Eyebrow
    y = centred(d, "T H E   W O R L D   I N   O N E   D A Y",
                font(SANS_B, 15), y, fill=GOLD)
    y += 6
    # Masthead
    y = centred(d, "THURSDAY 3 DECEMBER 2026", font(SERIF_B, 56), y)
    y += 4
    # Sub-head
    y = centred(d, "T H E   D A Y ' S   N E W S ,   I N   O N E   P I C T U R E",
                font(SANS, 15), y, fill=GOLD)
    y += 8
    # Double rule
    y = rule(d, y, width=4)
    y = rule(d, y + 3, width=1)
    y += 10

    # ---- Lead story: Korea / China ----
    y = kicker(d, "KOREA  ·  CHINA", y)
    y = headline(d, "Kim ends first North Korean state visit to China in 44 years",
                 y, MARGIN, CONTENT_W, size=33)
    y += 4
    y = body(d,
             "Kim Jong Un headed home by train on 3 December after a two-day state "
             "visit, touring Tianjin after meeting Xi Jinping twice — over tea and "
             "lunch at Zhongnanhai. It was the first state visit by a North Korean "
             "leader since Kim Il-sung in 1982.",
             y, MARGIN, CONTENT_W, size=16)
    y += 8
    y = rule(d, y, width=1, fill=GREY)
    y += 10

    # ---- Second tier: two columns ----
    col_w = (CONTENT_W - 24) // 2
    left_x = MARGIN
    right_x = MARGIN + col_w + 24
    top2 = y

    ly = kicker(d, "UNITED STATES", top2, x=left_x)
    ly = headline(d, "Trump seeks $1.5 trillion defence budget",
                  ly, left_x, col_w, size=23)
    ly = body(d,
              "The president urged Congress to approve a $1.5 trillion defence "
              "budget for fiscal 2027, saying it cannot be cut, and claimed China "
              "spends more than $4 trillion on its military.",
              ly, left_x, col_w, size=15)

    ry = kicker(d, "GERMANY", top2, x=right_x)
    ry = headline(d, "Berlin plans €6.7 billion space defence package",
                  ry, right_x, col_w, size=23)
    ry = body(d,
              "Germany plans a €6.7 billion space defence package, to be put to "
              "parliament in the coming weeks, German media report, citing "
              "confidential papers.",
              ry, right_x, col_w, size=15)

    y = max(ly, ry)
    d.line([(MARGIN + col_w + 12, top2), (MARGIN + col_w + 12, y)],
           fill=GREY, width=1)
    y += 10
    y = rule(d, y, width=1, fill=GREY)
    y += 10

    # ---- Third tier: three columns ----
    col3_w = (CONTENT_W - 48) // 3
    c1 = MARGIN
    c2 = MARGIN + col3_w + 24
    c3 = MARGIN + 2 * (col3_w + 24)
    top3 = y

    y1 = kicker(d, "TECHNOLOGY", top3, x=c1, size=13)
    y1 = headline(d, "Nvidia chief faces Senate over export controls",
                  y1, c1, col3_w, size=19)
    y1 = body(d,
              "Jensen Huang testifies publicly before the Senate Banking Committee "
              "at 10:00 ET on 3 December, after a 12-hour closed-door grilling on "
              "1 December. The Justice Department subpoenaed Nvidia in a "
              "chip-smuggling probe.",
              y1, c1, col3_w, size=14)

    y2 = kicker(d, "WEST BANK", top3, x=c2, size=13)
    y2 = headline(d, "Israel demolishes six settler outposts",
                  y2, c2, col3_w, size=19)
    y2 = body(d,
              "Israel demolished six settler outposts on 2 December in a rare "
              "crackdown after arson attacks on churches, arresting 13 settlers, "
              "in an operation dubbed Milestone.",
              y2, c2, col3_w, size=14)

    y3 = kicker(d, "DISASTER", top3, x=c3, size=13)
    y3 = headline(d, "224 dead as migrant boat capsizes off Mauritania",
                  y3, c3, col3_w, size=19)
    y3 = body(d,
              "A migrant boat capsized off Mauritania; at least 224 of the 395 "
              "people aboard died.",
              y3, c3, col3_w, size=14)

    y = max(y1, y2, y3)
    d.line([(c2 - 12, top3), (c2 - 12, y)], fill=GREY, width=1)
    d.line([(c3 - 12, top3), (c3 - 12, y)], fill=GREY, width=1)
    y += 10
    y = rule(d, y, width=1, fill=GREY)
    y += 10

    # ---- Also in the news ----
    fnt_k = font(SANS_B, 14)
    d.text((MARGIN, y), "ALSO IN THE NEWS", font=fnt_k, fill=BLUE)
    y += int(14 * 1.6)
    y = body(d,
             "The US Senate unanimously passed a second Epstein files bill on "
             "2 December, sending it to Trump's desk — the House passed it 419-4 "
             "on 1 December. Tanker attacks widened near the Strait of Hormuz, "
             "pushing oil above $96. Russian strikes on Kyiv killed 24. The UN "
             "condemned Myanmar airstrikes that killed about 80 civilians. "
             "Estonia sealed its Russia border over sabotage.",
             y, MARGIN, CONTENT_W, size=15)
    y += 10
    y = rule(d, y, width=1, fill=GREY)
    y += 10

    # ---- Numbers strip ----
    numbers = [
        ("44", "years since the last North\nKorean state visit to China"),
        ("$1.5tn", "defence budget Trump asks\nCongress to approve"),
        ("224", "dead in the Mauritania\nboat capsize"),
        ("6", "settler outposts demolished\nin the West Bank"),
    ]
    box_w = (CONTENT_W - 3 * 12) // 4
    box_h = 96
    f_num = font(SERIF_B, 34)
    f_cap = font(SANS, 12)
    for i, (num, cap) in enumerate(numbers):
        bx = MARGIN + i * (box_w + 12)
        d.rectangle([bx, y, bx + box_w, y + box_h], outline=GREY, width=1)
        nw = d.textlength(num, font=f_num)
        d.text((bx + (box_w - nw) / 2, y + 10), num, font=f_num, fill=RED)
        for j, cap_line in enumerate(cap.split("\n")):
            cw = d.textlength(cap_line, font=f_cap)
            d.text((bx + (box_w - cw) / 2, y + 54 + j * 15),
                   cap_line, font=f_cap, fill=INK)
    y += box_h + 14

    # ---- Footer ----
    y = rule(d, y, width=3)
    y += 8
    f_foot = font(SANS_B, 13)
    d.text((MARGIN, y), "THE WORLD · THURSDAY 3 DECEMBER 2026",
           font=f_foot, fill=INK)
    right = "ONE IMAGE · ONE DAY"
    rw = d.textlength(right, font=f_foot)
    d.text((W - MARGIN - rw, y), right, font=f_foot, fill=INK)
    y += int(13 * 1.5)

    img.save("entry.png", "PNG")
    print("final y:", y)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
