"""Final LinkedIn carousel: 3 design slides + 6 processed screenshots, all 1080x1920, assembled into one PDF."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math

W, H = 1080, 1920
BG = (26, 26, 26)
FG = (236, 232, 224)
DIM = (150, 145, 138)
ORANGE = (217, 119, 87)
PAD_X = 90

SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"

ROOT = Path("/home/user/personal")
OUT = ROOT / "slides_final"
OUT.mkdir(exist_ok=True)
SCREENSHOT_DIR = Path("/root/.claude/uploads/3be980fd-62c6-4068-b4e5-da79dc544483")


def font(size, weight="reg"):
    p = {"reg": SERIF_REG, "bold": SERIF_BOLD, "italic": SERIF_ITALIC}[weight]
    return ImageFont.truetype(p, size)


def wrap(text, fnt, max_w, draw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def draw_lines(draw, lines, fnt, x, y, lh, color=FG):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y


def asterisk(draw, cx, cy, size, color=ORANGE):
    for i in range(8):
        a = i * math.pi / 4
        draw.line([(cx, cy), (cx + size * math.cos(a), cy + size * math.sin(a))],
                  fill=color, width=5)


def header(draw, label):
    asterisk(draw, 105, 130, 26)
    draw.text((150, 112), label, font=font(32, "italic"), fill=DIM)


def footer(draw, page, total=9):
    """Bottom-right page indicator (used on text slides where there is space)."""
    txt = f"{page} / {total}"
    tw = draw.textlength(txt, font=font(26, "reg"))
    draw.text((W - PAD_X - tw, H - 70), txt, font=font(26, "reg"), fill=DIM)


def top_right_page(draw, page, total=9):
    """Top-right page indicator (used on screenshot slides to avoid overlap)."""
    txt = f"{page} / {total}"
    tw = draw.textlength(txt, font=font(26, "reg"))
    draw.text((W - PAD_X - tw, 42), txt, font=font(26, "reg"), fill=DIM)


# ---------- SLIDE 1: COVER ----------
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
header(d, "A short story about honest AI")

f_head = font(96, "bold")
head = wrap("Claude refused to agree with me today.", f_head, W - 2 * PAD_X, d)
y = 520
y = draw_lines(d, head, f_head, PAD_X, y, 110)

y += 60
f_sub = font(48, "reg")
sub = wrap("I asked if I could sue Anthropic. It said no — and explained why I was wrong.", f_sub, W - 2 * PAD_X, d)
y = draw_lines(d, sub, f_sub, PAD_X, y, 64, color=DIM)

# Soft divider above punchline
d.line([(PAD_X, H - 380), (PAD_X + 80, H - 380)], fill=ORANGE, width=3)

# Punchline
f_punch = font(50, "italic")
d.text((PAD_X, H - 330), "That's exactly the AI I want.", font=f_punch, fill=FG)

# Swipe cue
d.text((PAD_X, H - 200), "Swipe →", font=font(36, "bold"), fill=ORANGE)
footer(d, 1)
img.save(OUT / "01-cover.png", optimize=True)


# ---------- SLIDE 8: TAKEAWAYS ----------
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
header(d, "Three takeaways")

d.text((PAD_X, 260), "What I learned", font=font(86, "bold"), fill=FG)

takeaways = [
    ("01", "Safety filters will flag typos.\nThe fix is feedback, not a fight."),
    ("02", "Good AI isn't the one that agrees with you.\nIt's the one that disagrees when you're wrong\n— even about itself."),
    ("03", "Most products would have apologized.\nClaude told me I was wrong.\nThat's the higher form of respect."),
]

y = 580
f_num = font(48, "bold")
f_body = font(42, "reg")
for num, text in takeaways:
    d.text((PAD_X, y), num, font=f_num, fill=ORANGE)
    by = y
    for paragraph_line in text.split("\n"):
        body_lines = wrap(paragraph_line, f_body, W - PAD_X - 200, d)
        for ln in body_lines:
            d.text((PAD_X + 140, by), ln, font=f_body, fill=FG)
            by += 60
    y = by + 70

# Soft accent line at bottom above page number
d.line([(PAD_X, H - 160), (PAD_X + 80, H - 160)], fill=ORANGE, width=3)

footer(d, 8)
img.save(OUT / "08-takeaways.png", optimize=True)


# ---------- SLIDE 9: CTA ----------
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
header(d, "Your turn")

f_q = font(82, "bold")
q = wrap("Ever had a legit query blocked by an AI filter?", f_q, W - 2 * PAD_X, d)
y = 600
y = draw_lines(d, q, f_q, PAD_X, y, 100)

y += 60
f_p = font(44, "italic")
p = wrap("Did you fight it, report it, or move on?", f_p, W - 2 * PAD_X, d)
y = draw_lines(d, p, f_p, PAD_X, y, 60, color=DIM)

d.text((PAD_X, H - 480), "Comment below ↓", font=font(54, "bold"), fill=ORANGE)

# Divider
d.line([(PAD_X, H - 320), (W - PAD_X, H - 320)], fill=DIM, width=2)

d.text((PAD_X, H - 270), "Mohd Bilal", font=font(40, "bold"), fill=FG)
d.text((PAD_X, H - 215), "linkedin.com/in/mohdbilal2000", font=font(30, "reg"), fill=DIM)

footer(d, 9)
img.save(OUT / "09-cta.png", optimize=True)


# ---------- SCREENSHOTS 2-7 ----------
# (filename, slide_num, label, top_crop_px, bottom_crop_px) at native 1220x2712
# top_crop: removes phone status bar + any unwanted top area
# bottom_crop: removes input bar / unwanted bottom; SET TO 0 to preserve feedback dialogs and chat-paused UI
mapping = [
    ("f5ec1013-1000260546.jpg", 2, "The typo",                          130, 560),
    ("07ba233a-1000260547.jpg", 3, "Claude admits the false positive",   130, 560),
    ("facfb770-1000260548.jpg", 4, "It agrees to help",                  130, 560),
    ("81c6e224-1000260550.jpg", 5, "I left feedback",                    130,   0),
    ("b533fe6d-1000260606.jpg", 6, "I asked: can I sue?",                130,   0),
    ("4414ac02-1000260607.jpg", 7, "Claude's honest answer",             130,   0),
]


def process_screenshot(src_path, slide_num, label, top_crop, bottom_crop):
    src = Image.open(src_path).convert("RGB")
    sw, sh = src.size
    src = src.crop((0, top_crop, sw, sh - bottom_crop))
    cw, ch = src.size
    # Scale to width=1080
    new_h = int(ch * 1080 / cw)
    src = src.resize((1080, new_h), Image.LANCZOS)

    canvas = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(canvas)

    # Minimal chrome: 90px label strip at top, page number bottom-right
    LABEL_H = 90
    avail_h = H - LABEL_H  # 1830

    if new_h > avail_h:
        # Scale down preserving aspect, fit by height
        scale = avail_h / new_h
        new_w = int(1080 * scale)
        new_h = avail_h
        src = src.resize((new_w, new_h), Image.LANCZOS)
    else:
        new_w = 1080

    x = (W - new_w) // 2
    y = LABEL_H + (avail_h - new_h) // 2
    canvas.paste(src, (x, y))

    # Top label (left) + page number (right) — symmetric chrome
    asterisk(d, 60, 50, 16)
    d.text((90, 36), label, font=font(28, "italic"), fill=DIM)
    top_right_page(d, slide_num)

    canvas.save(OUT / f"{slide_num:02d}-screenshot.png", optimize=True)


for fname, num, label, tc, bc in mapping:
    process_screenshot(SCREENSHOT_DIR / fname, num, label, tc, bc)


# ---------- ASSEMBLE PDF ----------
files = sorted(OUT.glob("*.png"))
images = [Image.open(f).convert("RGB") for f in files]
pdf_path = ROOT / "linkedin-carousel.pdf"
images[0].save(pdf_path, save_all=True, append_images=images[1:], resolution=72.0)
print(f"PDF: {pdf_path} ({pdf_path.stat().st_size // 1024} KB, {len(images)} pages)")

# Also save a single tall composite as fallback (single-image alternative)
# 9 slides stacked vertically, scaled down
fallback_w = 1080
fallback = Image.new("RGB", (fallback_w, H * 9), BG)
for i, im in enumerate(images):
    fallback.paste(im, (0, i * H))
fallback.thumbnail((1080, 6000), Image.LANCZOS)
fallback.save(ROOT / "linkedin-single-image.jpg", quality=88, optimize=True)
print(f"Single-image fallback: {ROOT / 'linkedin-single-image.jpg'} ({(ROOT / 'linkedin-single-image.jpg').stat().st_size // 1024} KB)")

print("\nSlides:")
for f in files:
    print(f"  {f.name}")
