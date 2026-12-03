#!/usr/bin/env python3
"""Render the news-image-20261203 front page (1024x1024) with PIL.
No Chromium on this machine; layout mirrors the 20261121 image.html spec
(same masthead, kickers, rules, column structure, palette).
Deterministic: fixed text, fixed fonts, no timestamps; PNG written with
PIL defaults so repeated runs are byte-identical.

Layout, top to bottom: a centred masthead with the date; a full-width
lead story; a two-column row for the second-tier stories; a three-column
row for the third tier; a one-line round-up of the day's other stories;
a strip of four boxed figures; and a footer rule with the date. Column
widths are derived from the page margins, so the grid always spans the
page exactly. Text is wrapped by measured width, never by character
count, so a longer headline simply takes another line instead of
overflowing its column.

Vertical budget: the gaps are kept tight on purpose so the footer text
lands at about y=993, inside the 1024 canvas; the first draft ran to
y=1070 and clipped the numbers strip and the footer clean off the page.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (248, 244, 236)
INK = (20, 20, 20)
BODY = (51, 51, 51)
RULE = (154, 145, 126)
RED = (185, 28, 28)
BLUE = (30, 58, 95)
GOLD = (138, 122, 92)
GREY = (85, 85, 85)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
MX = 40
CW = W - 2 * MX

def text_w(s, f):
    return d.textbbox((0, 0), s, font=f)[2]

def wrap(s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(s, f, x, y, max_w, fill, spacing=4):
    for ln in wrap(s, f, max_w):
        d.text((x, y), ln, font=f, fill=fill)
        y += f.size + spacing
    return y

def spaced_center(s, f, y, fill, tracking=6):
    total = sum(text_w(c, f) + tracking for c in s) - tracking
    x = (W - total) // 2
    for c in s:
        d.text((x, y), c, font=f, fill=fill)
        x += text_w(c, f) + tracking
    return y + f.size

def rule(y, color=RULE, width=1):
    d.line([(MX, y), (W - MX, y)], fill=color, width=width)
    return y + width

y = 22
y = spaced_center("THE WORLD IN ONE DAY", font(SANS, 17), y, GOLD, tracking=7)
y += 6
f_mast = font(SERIF_B, 52)
t = "THURSDAY 3 DECEMBER 2026"
d.text(((W - text_w(t, f_mast)) // 2, y), t, font=f_mast, fill=INK)
y += 56
y = spaced_center("THE DAY'S NEWS, IN ONE PICTURE", font(SANS, 16), y, GREY, tracking=3)
y += 8
d.line([(MX, y), (W - MX, y)], fill=INK, width=4)
y += 4
d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
y += 12

# ---- lead story ----
# The day's biggest story gets the full width and the largest headline.
# The kicker names the theatre, not the country, so the reader knows where
# before they know who.
f_kick = font(SANS_B, 16)
d.text((MX, y), "KOREA  ·  CHINA", font=f_kick, fill=RED)
y += 22
f_lead = font(SERIF_B, 40)
y = draw_wrapped("Kim heads home after first state visit to China in 44 years", f_lead, MX, y, CW, INK, spacing=2)
y += 4
f_body = font(SERIF, 20)
y = draw_wrapped(
    "Kim Jong Un tours Tianjin and boards his train home after a two-day state visit, the "
    "first by a North Korean leader since 1982; he met Xi Jinping twice, over tea and lunch "
    "at Zhongnanhai.",
    f_body, MX, y, CW, BODY, spacing=3)
y += 10
y = rule(y)
y += 12

# ---- row 2: two columns ----
# The two second-tier stories share the width; a vertical rule separates
# them, and each column's height is independent, so the row's baseline is
# whichever column runs longer.
col_w = (CW - 36) // 2
y2 = y
f_h3 = font(SERIF_B, 27)
f_p2 = font(SERIF, 18)
def col(x, w, kicker, head, body, y0):
    """Draw one column: red kicker, bold headline, body text; return its end y."""
    yy = y0
    d.text((x, yy), kicker, font=f_kick, fill=RED)
    yy += 25
    yy = draw_wrapped(head, f_h3, x, yy, w, INK, spacing=2)
    yy += 5
    yy = draw_wrapped(body, f_p2, x, yy, w, BODY, spacing=3)
    return yy
end_l = col(MX, col_w, "UNITED STATES",
            "Trump demands a $1.5 trillion defence budget",
            "Trump urges Congress to approve a record $1.5 trillion military budget for fiscal "
            "2027, warning cuts would risk America's edge over China, which he says spends "
            "more than $4 trillion.", y2)
d.line([(MX + col_w + 18, y2), (MX + col_w + 18, max(end_l, y2 + 150))], fill=RULE, width=1)
end_r = col(MX + col_w + 36, col_w, "GERMANY",
            "Germany plans a €6.7bn space defence package",
            "Berlin plans to boost the armed forces' space capabilities with a €6.7 billion "
            "package to be put to parliament in the coming weeks, German media report, citing "
            "confidential papers.", y2)
y = max(end_l, end_r) + 10
y = rule(y)
y += 12

# ---- row 3: three columns ----
# The third tier is three shorter stories; headlines shrink a step so three
# columns fit without crowding, and the same vertical-rule separation as
# row 2 keeps the grid consistent.
col3 = (CW - 60) // 3
f_h3b = font(SERIF_B, 23)
f_p3 = font(SERIF, 16)
def col3f(x, w, kicker, head, body, y0):
    """Draw one of the three narrow columns; return its end y."""
    yy = y0
    d.text((x, yy), kicker, font=f_kick, fill=RED)
    yy += 25
    yy = draw_wrapped(head, f_h3b, x, yy, w, INK, spacing=2)
    yy += 5
    yy = draw_wrapped(body, f_p3, x, yy, w, BODY, spacing=3)
    return yy
e1 = col3f(MX, col3, "TECHNOLOGY",
           "Nvidia chief faces Senate hearing on China chips",
           "Jensen Huang testifies publicly before the Senate Banking Committee on export "
           "controls, after a 12-hour closed-door grilling on 1 December; the Justice "
           "Department subpoenas Nvidia in a chip-smuggling probe.", y)
x2 = MX + col3 + 30
d.line([(x2 - 15, y), (x2 - 15, y + 150)], fill=RULE, width=1)
e2 = col3f(x2, col3, "WEST BANK",
           "Israel demolishes six settler outposts",
           "Troops dismantle six outposts in a rare crackdown after arson attacks on churches, "
           "arresting 13 settlers in an operation dubbed Milestone.", y)
x3 = MX + 2 * col3 + 60
d.line([(x3 - 15, y), (x3 - 15, y + 150)], fill=RULE, width=1)
e3 = col3f(x3, col3, "DISASTER",
           "Migrant boat capsizes off Mauritania; 224 dead",
           "At least 224 of 395 people aboard die when a migrant boat capsizes off Mauritania, "
           "in one of the year's deadliest shipwrecks.", y)
y = max(e1, e2, e3) + 10
y = rule(y)
y += 10

# ---- also ----
# One-line round-up of the day's other verified stories, kept short so the
# strip never wraps past three lines at this width.
d.text((MX, y), "ALSO IN THE NEWS", font=f_kick, fill=BLUE)
y += 22
f_also = font(SERIF, 17)
y = draw_wrapped(
    "Epstein files: the Senate unanimously passes a second transparency bill, sending it to "
    "Trump's desk.  ·  Tanker attacks widen near Hormuz, pushing oil above $96.  ·  Russian "
    "strikes on Kyiv kill 24.  ·  The UN condemns Myanmar airstrikes that killed about 80 "
    "civilians.  ·  Estonia seals its Russia border over sabotage.",
    f_also, MX, y, CW, BODY, spacing=3)
y += 8

# ---- numbers strip ----
# Four boxed figures, one per lead story, so a reader scanning the page gets
# the day in numbers. Box width is derived from the column width so the
# strip always spans the page exactly, whatever the gutter is.
figures = [("44", "years since the last North Korean state visit to China"),
           ("$1.5tn", "defence budget Trump asks Congress to approve"),
           ("224", "dead in the Mauritania boat capsize"),
           ("6", "settler outposts demolished in the West Bank")]
gutter = 24
box_w = (CW - 3 * gutter) // 4
box_h = 88
top = y
for i, (figure, caption) in enumerate(figures):
    x0 = MX + i * (box_w + gutter)
    d.rectangle([x0, top, x0 + box_w, top + box_h], outline=RULE, width=1)
    fn = font(SERIF_B, 28)
    d.text((x0 + (box_w - text_w(figure, fn)) // 2, top + 10), figure, font=fn, fill=RED)
    ft = font(SANS, 13)
    caption_lines = wrap(caption, ft, box_w - 16)
    yy = top + 46
    for ln in caption_lines:
        d.text((x0 + (box_w - text_w(ln, ft)) // 2, yy), ln, font=ft, fill=BODY)
        yy += 17
y = top + box_h + 10

# ---- footer ----
d.line([(MX, y), (W - MX, y)], fill=INK, width=4)
y += 8
f_foot = font(SANS, 14)
d.text((MX, y), "THE WORLD  ·  THURSDAY 3 DECEMBER 2026", font=f_foot, fill=GREY)
r = "ONE IMAGE  ·  ONE DAY"
d.text((W - MX - text_w(r, f_foot), y), r, font=f_foot, fill=GREY)
print("final y:", y, "canvas:", H)
import os
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"))
print("saved entry.png")
