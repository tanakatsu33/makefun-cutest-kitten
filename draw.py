"""Flat storybook illustration: a tiny white kitten peeking out of a pastel pink teacup."""
import math
from pathlib import Path

from PIL import Image, ImageDraw

SIZE = 1024
S = 2  # supersample factor for smooth edges
W = SIZE * S

CREAM = (253, 244, 227)
PINK = (248, 187, 208)
PINK_DARK = (232, 150, 178)
PINK_LIGHT = (253, 216, 228)
WHITE = (255, 255, 255)
OUTLINE = (120, 86, 96)
TEAL = (38, 166, 154)
TEAL_DARK = (0, 105, 92)
NOSE = (244, 143, 177)
BOW = (240, 98, 146)
BOW_DARK = (216, 67, 120)
CORAL = (255, 127, 110)
CORAL_DARK = (230, 95, 80)
SAUCER = (255, 250, 245)
SAUCER_SHADE = (240, 222, 226)
STEAM = (250, 205, 220)  # soft pink: visible on cream without a heavy outline
BLUSH = (255, 182, 193)


def s(*v):
    return [x * S for x in v]


def heart(draw, cx, cy, size, fill, outline=None, width=0):
    pts = []
    for i in range(120):
        t = 2 * math.pi * i / 120
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append(((cx + x * size / 32) * S, (cy - y * size / 32) * S))
    draw.polygon(pts, fill=fill, outline=outline, width=width * S if width else 0)


def main():
    img = Image.new("RGB", (W, W), CREAM)
    d = ImageDraw.Draw(img)
    ow = 6 * S

    # soft background dots
    for x, y, r in [(150, 180, 18), (880, 140, 14), (110, 620, 12), (930, 560, 16), (820, 330, 10), (240, 380, 9)]:
        d.ellipse(s(x - r, y - r, x + r, y + r), fill=(250, 228, 214))

    # ground shadow
    d.ellipse(s(140, 830, 900, 930), fill=(243, 228, 205))

    # saucer
    d.ellipse(s(170, 760, 860, 900), fill=SAUCER, outline=OUTLINE, width=ow)
    d.ellipse(s(290, 790, 740, 870), fill=SAUCER_SHADE)

    # kitten ears (behind head)
    for ex, flip in [(390, -1), (634, 1)]:
        tip = (ex + flip * 30, 250)
        d.polygon([tuple(s(ex - 75, 400)), tuple(s(*tip)), tuple(s(ex + 75, 400))], fill=WHITE, outline=OUTLINE, width=ow)
        d.polygon([tuple(s(ex - 38, 385)), tuple(s(tip[0], tip[1] + 50)), tuple(s(ex + 38, 385))], fill=PINK_LIGHT)

    # kitten head
    d.ellipse(s(300, 320, 724, 680), fill=WHITE, outline=OUTLINE, width=ow)

    # paws on rim
    for px in (395, 630):
        d.ellipse(s(px - 55, 545, px + 55, 615), fill=WHITE, outline=OUTLINE, width=ow)
        for t in (-20, 0, 20):
            d.line(s(px + t, 585, px + t, 605), fill=OUTLINE, width=4 * S)

    # eyes
    for ex in (425, 599):
        d.ellipse(s(ex - 55, 430, ex + 55, 545), fill=TEAL, outline=OUTLINE, width=ow)
        d.ellipse(s(ex - 28, 455, ex + 28, 530), fill=TEAL_DARK)
        d.ellipse(s(ex - 32, 445, ex - 2, 478), fill=WHITE)
        d.ellipse(s(ex + 12, 500, ex + 26, 514), fill=WHITE)

    # blush
    d.ellipse(s(335, 535, 385, 560), fill=BLUSH)
    d.ellipse(s(639, 535, 689, 560), fill=BLUSH)

    # nose and mouth
    d.polygon([tuple(s(497, 548)), tuple(s(527, 548)), tuple(s(512, 565))], fill=NOSE)
    d.arc(s(485, 552, 512, 582), 0, 160, fill=OUTLINE, width=4 * S)
    d.arc(s(512, 552, 539, 582), 20, 180, fill=OUTLINE, width=4 * S)

    # whiskers
    # whiskers at cheek level, starting at the head edge so they clear the paws
    for dy in (-10, 10):
        d.line(s(318, 525 + dy, 240, 518 + dy * 2), fill=OUTLINE, width=3 * S)
        d.line(s(706, 525 + dy, 784, 518 + dy * 2), fill=OUTLINE, width=3 * S)

    # pink bow on right ear
    bx, by = 650, 315
    d.polygon([tuple(s(bx, by)), tuple(s(bx - 65, by - 45)), tuple(s(bx - 65, by + 45))], fill=BOW, outline=BOW_DARK, width=4 * S)
    d.polygon([tuple(s(bx, by)), tuple(s(bx + 65, by - 45)), tuple(s(bx + 65, by + 45))], fill=BOW, outline=BOW_DARK, width=4 * S)
    d.ellipse(s(bx - 18, by - 18, bx + 18, by + 18), fill=BOW_DARK)

    # teacup handle (right side)
    d.ellipse(s(700, 620, 860, 780), outline=OUTLINE, width=34 * S)
    d.ellipse(s(700, 620, 860, 780), outline=PINK, width=22 * S)

    # teacup body: rim ellipse top, rounded bottom
    body = [(220, 600)]
    for i in range(41):
        t = math.pi * i / 40
        body.append((512 - 292 * math.cos(t), 600 + 230 * math.sin(t) ** 0.9))
    body.append((804, 600))
    d.polygon([(x * S, y * S) for x, y in body], fill=PINK, outline=OUTLINE, width=ow)
    # cup band and decoration
    d.arc(s(230, 500, 794, 760), 20, 160, fill=PINK_DARK, width=10 * S)
    for hx in (360, 512, 664):
        heart(d, hx, 700, 46, WHITE)
    # rim (front lip) drawn over paws' lower edge
    d.arc(s(220, 570, 804, 630), 0, 180, fill=OUTLINE, width=ow)
    d.arc(s(220, 566, 804, 622), 0, 180, fill=PINK_LIGHT, width=8 * S)
    # cup foot
    d.rounded_rectangle(s(400, 805, 624, 835), radius=14 * S, fill=PINK_DARK, outline=OUTLINE, width=ow)

    # heart-shaped steam curls
    # each curl rises from the rim and ends exactly at its heart's bottom tip
    rim_y = 585
    for hx, hy, hs, x_rim in [(230, 250, 60, 255), (800, 230, 54, 775)]:
        tip_y = hy + 17 * hs / 32  # bottom point of the parametric heart
        n = 40
        pts = []
        for i in range(n + 1):
            f = i / n  # 0 at rim, 1 at heart tip
            x = x_rim + (hx - x_rim) * f + 22 * math.sin(f * 2 * math.pi) * (1 - f * 0.6)
            y = rim_y + (tip_y - rim_y) * f
            pts.append((x * S, y * S))
        d.line(pts, fill=STEAM, width=9 * S, joint="curve")
        heart(d, hx, hy, hs, STEAM)
    # two small drifting hearts higher up
    heart(d, 195, 130, 32, STEAM)
    heart(d, 840, 110, 28, STEAM)

    # yarn ball (front right), texture clipped to the ball
    yx, yy, yr = 845, 835, 85  # right edge at 930: closer to the saucer's left margin
    d.line(s(yx - 80, yy + 50, yx - 150, yy + 85, yx - 230, yy + 78, yx - 300, yy + 100), fill=CORAL, width=7 * S, joint="curve")
    ball = Image.new("RGB", (W, W), CORAL)
    bd = ImageDraw.Draw(ball)
    for k in range(-2, 3):
        off = k * 30
        bd.arc(s(yx - yr + off, yy - yr, yx + yr + off, yy + yr), 110, 250, fill=CORAL_DARK, width=5 * S)
    bd.arc(s(yx - 70, yy - 60, yx + 70, yy + 80), 200, 340, fill=CORAL_DARK, width=5 * S)
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).ellipse(s(yx - yr, yy - yr, yx + yr, yy + yr), fill=255)
    img.paste(ball, (0, 0), mask)
    d.ellipse(s(yx - yr, yy - yr, yx + yr, yy + yr), outline=OUTLINE, width=ow)

    out = img.resize((SIZE, SIZE), Image.LANCZOS)
    path = Path(__file__).resolve().parent / "entry.png"
    out.save(path)
    print(f"saved {path} {out.size}")


if __name__ == "__main__":
    main()
