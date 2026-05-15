"""Generate 3 LinkedIn carousel slides to bookend the 6 raw Claude screenshots."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W, H = 1080, 1350
BG = (26, 26, 26)          # Claude chat dark bg
FG = (236, 232, 224)       # Claude off-white text
DIM = (150, 145, 138)      # Muted secondary
ORANGE = (217, 119, 87)    # Claude asterisk orange

SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"

OUT = Path("/home/user/personal/slides")
OUT.mkdir(exist_ok=True)


def font(size, weight="reg"):
    path = {"reg": SERIF_REG, "bold": SERIF_BOLD, "italic": SERIF_ITALIC}[weight]
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=fnt) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, fnt, x, y, line_height, color=FG, align="left"):
    for ln in lines:
        if align == "center":
            tw = draw.textlength(ln, font=fnt)
            draw.text((W / 2 - tw / 2, y), ln, font=fnt, fill=color)
        else:
            draw.text((x, y), ln, font=fnt, fill=color)
        y += line_height
    return y


def draw_asterisk(draw, cx, cy, size, color=ORANGE):
    """Claude-style 8-pointed asterisk."""
    import math
    for i in range(8):
        angle = i * math.pi / 4
        x2 = cx + size * math.cos(angle)
        y2 = cy + size * math.sin(angle)
        draw.line([(cx, cy), (x2, y2)], fill=color, width=4)


# ---------- SLIDE 1: COVER ----------
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

draw_asterisk(d, 90, 110, 22)

# Top label
d.text((130, 95), "A short story about honest AI", font=font(28, "italic"), fill=DIM)

# Headline
f_head = font(82, "bold")
head_lines = wrap("Claude refused to agree with me today.", f_head, W - 180, d)
y = 360
y = draw_lines(d, head_lines, f_head, 90, y, 96)

# Subhead
y += 50
f_sub = font(44, "reg")
sub_lines = wrap("I asked if I could sue Anthropic. It said no — and explained why I was wrong.", f_sub, W - 180, d)
y = draw_lines(d, sub_lines, f_sub, 90, y, 60, color=DIM)

# Bottom punchline
f_punch = font(40, "italic")
punch = "That's exactly the AI I want."
pw = d.textlength(punch, font=f_punch)
d.text((90, H - 220), punch, font=f_punch, fill=FG)

# Swipe indicator
d.text((90, H - 110), "Swipe →", font=font(28, "reg"), fill=ORANGE)

img.save(OUT / "slide-01-cover.png", optimize=True)


# ---------- SLIDE 8: TAKEAWAYS ----------
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

draw_asterisk(d, 90, 110, 22)
d.text((130, 95), "Three takeaways", font=font(28, "italic"), fill=DIM)

# Header
d.text((90, 200), "What this taught me", font=font(64, "bold"), fill=FG)

# Takeaways
takeaways = [
    ("01", "Safety filters will flag typos. The fix is feedback, not a fight."),
    ("02", "Good AI isn't the one that always agrees with you. It's the one that disagrees when you're wrong — even about itself."),
    ("03", "Most products would have apologized. Claude told me I was wrong. That's the higher form of respect."),
]

y = 360
f_num = font(40, "bold")
f_body = font(36, "reg")
for num, text in takeaways:
    d.text((90, y), num, font=f_num, fill=ORANGE)
    body_lines = wrap(text, f_body, W - 220, d)
    by = y
    for ln in body_lines:
        d.text((180, by), ln, font=f_body, fill=FG)
        by += 50
    y = by + 50

img.save(OUT / "slide-08-takeaways.png", optimize=True)


# ---------- SLIDE 9: CTA ----------
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

draw_asterisk(d, 90, 110, 22)
d.text((130, 95), "Your turn", font=font(28, "italic"), fill=DIM)

# Big question
f_q = font(70, "bold")
q_lines = wrap("Ever had a legit query blocked by an AI filter?", f_q, W - 180, d)
y = 420
y = draw_lines(d, q_lines, f_q, 90, y, 88)

# Prompt
y += 50
f_p = font(40, "italic")
p_lines = wrap("Did you fight it, report it, or move on?", f_p, W - 180, d)
y = draw_lines(d, p_lines, f_p, 90, y, 56, color=DIM)

# CTA arrow + tag
d.text((90, H - 280), "Comment below ↓", font=font(44, "bold"), fill=ORANGE)
d.text((90, H - 160), "— Mohd Bilal", font=font(32, "italic"), fill=DIM)
d.text((90, H - 110), "linkedin.com/in/mohdbilal2000", font=font(26, "reg"), fill=DIM)

img.save(OUT / "slide-09-cta.png", optimize=True)

print("Generated:")
for p in sorted(OUT.glob("slide-*.png")):
    print(f"  {p} ({p.stat().st_size // 1024} KB)")
