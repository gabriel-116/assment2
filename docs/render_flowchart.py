"""Render the BIT235 flow chart to PNG (mirrors the .drawio geometry 1:1)."""
import math
from PIL import Image, ImageDraw, ImageFont

S = 3          # supersampling factor
W, H = 900, 740

C_TITLE_F, C_TITLE_S = "#1F35C4", "#101E80"
C_BLUE_F, C_BLUE_S = "#5B9BD5", "#2E5F91"
C_GREEN_F, C_GREEN_S = "#00C21C", "#006B10"
C_RED_F, C_RED_S = "#FF6B6B", "#B00000"
C_GREY_F, C_GREY_S = "#C9C9C9", "#666666"
C_YELL_F, C_YELL_S = "#FFFF66", "#B0B000"
C_PERSON_F, C_PERSON_S = "#00B050", "#006B33"
C_EDGE = "#333333"

FONT_REG = "C:/Windows/Fonts/arial.ttf"
FONT_BLD = "C:/Windows/Fonts/arialbd.ttf"


def sc(*v):
    return [x * S for x in v]


def font(size, bold=False):
    return ImageFont.truetype(FONT_BLD if bold else FONT_REG, int(size * S))


img = Image.new("RGB", (W * S, H * S), "white")
d = ImageDraw.Draw(img)


def box(x, y, w, h, fill, stroke, width=1, radius=0):
    if radius:
        d.rounded_rectangle(sc(x, y, x + w, y + h), radius=radius * S, fill=fill,
                            outline=stroke, width=width * S)
    else:
        d.rectangle(sc(x, y, x + w, y + h), fill=fill, outline=stroke, width=width * S)


def ctext(cx, cy, lines, size=12, bold=False, color="black", spacing=1.25):
    f = font(size, bold)
    lh = size * spacing * S
    total = lh * len(lines)
    y = cy * S - total / 2 + lh / 2
    for line in lines:
        d.text((cx * S, y), line, font=f, fill=color, anchor="mm")
        y += lh


def arrow_head(x, y, dx, dy, size=9):
    ang = math.atan2(dy, dx)
    p1 = (x * S, y * S)
    a1 = ang + math.radians(155)
    a2 = ang - math.radians(155)
    p2 = ((x + size * math.cos(a1)) * S, (y + size * math.sin(a1)) * S)
    p3 = ((x + size * math.cos(a2)) * S, (y + size * math.sin(a2)) * S)
    d.polygon([p1, p2, p3], fill=C_EDGE)


def line(points, dashed=False, arrow=True):
    pts = [(px * S, py * S) for px, py in points]
    if not dashed:
        d.line(pts, fill=C_EDGE, width=int(1.5 * S), joint="curve")
    else:
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            seg = math.hypot(x2 - x1, y2 - y1)
            step, pos = 7 * S, 0.0
            while pos < seg:
                end = min(pos + step * 0.62, seg)
                t1, t2 = pos / seg, end / seg
                d.line([(x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1),
                        (x1 + (x2 - x1) * t2, y1 + (y2 - y1) * t2)],
                       fill="#7A7A00", width=int(1.5 * S))
                pos += step
    if arrow:
        (x1, y1), (x2, y2) = points[-2], points[-1]
        arrow_head(x2, y2, x2 - x1, y2 - y1)


# ---------- title bar ----------
box(10, 10, 880, 40, C_TITLE_F, C_TITLE_S)
ctext(450, 30, ["Wiki Admin Login Flowchart"], size=20, bold=True, color="white")

# ---------- admin actor ----------
d.ellipse(sc(441, 84, 469, 112), fill=C_PERSON_F, outline=C_PERSON_S, width=int(1.5 * S))
d.pieslice(sc(429, 108, 481, 162), 180, 360, fill=C_PERSON_F, outline=C_PERSON_S,
           width=int(1.5 * S))
d.line(sc(429, 135, 481, 135), fill="white")  # flat base of the shoulders
ctext(455, 152, ["Admin"], size=12)

# ---------- login page ----------
box(375, 200, 170, 50, C_BLUE_F, C_BLUE_S)
ctext(460, 225, ["Login Page", "(login.html)"], size=13, bold=True, color="white")

# ---------- decision diamond ----------
d.polygon([(460 * S, 300 * S), (545 * S, 355 * S), (460 * S, 410 * S), (375 * S, 355 * S)],
          fill=C_RED_F, outline=C_RED_S, width=int(1.5 * S))
ctext(460, 355, ["Valid username", "and password?"], size=12, color="white")

# ---------- error page ----------
box(630, 330, 155, 50, C_BLUE_F, C_BLUE_S)
ctext(707, 355, ["Error Page", "(error.html)"], size=13, bold=True, color="white")

# ---------- welcome page ----------
box(375, 500, 170, 55, C_GREEN_F, C_GREEN_S)
ctext(460, 527, ["Welcome Page", "(welcome.html)"], size=13, bold=True, color="white")

# ---------- back to login ----------
box(380, 610, 160, 45, C_GREY_F, C_GREY_S, radius=9)
ctext(460, 632, ["Back to Login"], size=12)

# ---------- credentials cylinder ----------
cx1, cy1, cw, ch, ry = 95, 295, 180, 95, 14
d.rectangle(sc(cx1, cy1 + ry, cx1 + cw, cy1 + ch - ry), fill=C_YELL_F)
d.pieslice(sc(cx1, cy1 + ch - 2 * ry, cx1 + cw, cy1 + ch), 0, 180, fill=C_YELL_F,
           outline=C_YELL_S, width=int(1.5 * S))
d.line([c * S for c in (cx1, cy1 + ry, cx1, cy1 + ch - ry)], fill=C_YELL_S, width=int(1.5 * S))
d.line([c * S for c in (cx1 + cw, cy1 + ry, cx1 + cw, cy1 + ch - ry)], fill=C_YELL_S,
       width=int(1.5 * S))
d.ellipse(sc(cx1, cy1, cx1 + cw, cy1 + 2 * ry), fill=C_YELL_F, outline=C_YELL_S,
          width=int(1.5 * S))
ctext(cx1 + cw / 2, cy1 + ch / 2 + 4, ["Hard-coded Credentials", "(yilu / 123)"], size=12)

# ---------- edges ----------
line([(455, 140), (455, 200)])                       # admin -> login
line([(455, 250), (455, 300)])                       # login -> decision
line([(455, 410), (455, 500)])                       # decision -> welcome (Yes)
line([(545, 355), (630, 355)])                       # decision -> error (No)
line([(707, 330), (707, 225), (545, 225)])           # error -> login (Try again)
line([(460, 555), (460, 610)])                       # welcome -> back
line([(380, 632), (300, 632), (300, 225), (375, 225)])  # back -> login
line([(275, 342), (375, 352)], dashed=True)          # credentials -> decision

# ---------- edge labels ----------
ctext(469, 455, ["Yes"], size=11)
ctext(578, 342, ["No"], size=11)
ctext(620, 212, ["Try again"], size=11)
d.text((318 * S, 320 * S), "look up", font=font(10), fill="#5C5C00", anchor="mm")

img = img.resize((W, H), Image.LANCZOS)
out = r"C:/Users/23822/WorkBuddy/2026-12-01-01-03-10/bit235/docs/Wiki_Admin_Login_Flowchart.png"
img.save(out, dpi=(200, 200))
print("saved", out, img.size)
