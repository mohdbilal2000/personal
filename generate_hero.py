"""Hero-image alternative: one arresting single-image post for small-account LinkedIn."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
from pathlib import Path
import math

W, H = 1080, 1350  # 4:5 — proven engagement winner for single image on LinkedIn 2026
BG = (20, 20, 20)
FG = (240, 236, 228)
DIM = (160, 154, 146)
ORANGE = (217, 119, 87)
HIGHLIGHT = (255, 230, 140)   # subtle highlighter yellow
PAD = 80

REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
ITAL = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

ROOT = Path("/home/user/personal")
OUT = ROOT / "hero"
OUT.mkdir(exist_ok=True)
SCREENSHOT_DIR = Path("/root/.claude/uploads/3be980fd-62c6-4068-b4e5-da79dc544483")


def f(size, path=BOLD):
    return ImageFont.truetype(path, size)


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


# Open the strongest single screenshot — b533fe6d (the lawsuit answer)
src = Image.open(SCREENSHOT_DIR / "b533fe6d-1000260606.jpg").convert("RGB")
sw, sh = src.size  # 1220 x 2712

# Tight crop on the key moment only: starts at "Can i sue them" bubble, ends after
# "Any lawyer would tell you the same." paragraph
crop = src.crop((0, 700, 1220, 1500))
cw, ch = crop.size  # 1220 x 800

# ---------- HERO IMAGE ----------
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# TOP BAR — provocative hook overlay
hook_font = f(78, BOLD)
hook = "I tried to sue Anthropic."
d.text((PAD, 60), hook, font=hook_font, fill=FG)

sub_font = f(36, ITAL)
sub = "Their own AI talked me out of it."
d.text((PAD, 160), sub, font=sub_font, fill=ORANGE)

# Subtle divider
d.line([(PAD, 230), (W - PAD, 230)], fill=DIM, width=1)

# SCREENSHOT — placed prominently in the middle
# Scale to fit available width
target_w = W - 2 * PAD
scale = target_w / cw
scr_w = target_w
scr_h = int(ch * scale)
scr = crop.resize((scr_w, scr_h), Image.LANCZOS)

# Slight darken to integrate with frame
enh = ImageEnhance.Brightness(scr)
scr = enh.enhance(0.92)

scr_y = 280
img.paste(scr, (PAD, scr_y))

# Subtle border around screenshot
d.rectangle([(PAD - 2, scr_y - 2), (PAD + scr_w + 2, scr_y + scr_h + 2)],
            outline=(60, 60, 60), width=2)

# HIGHLIGHT OVERLAY — draw a translucent highlighter on the key phrase
# "no, you don't have a viable lawsuit here"
# Locate it in the scaled screenshot. In original it's around y=655-770 within the crop region we took.
# We cropped y=360 to y=1520, then scaled by `scale`.
# Original Y of the key phrase (after crop): ~y=295 to y=410 (approx, the first paragraph)
hl_y1 = scr_y + int(295 * scale)
hl_y2 = scr_y + int(420 * scale)
# Draw a semi-transparent yellow band on the side as visual emphasis
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
od.rectangle([(PAD - 18, hl_y1), (PAD - 6, hl_y2)], fill=(*ORANGE, 200))
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img)

# Annotation arrow + label pointing to the highlight (left margin)
# But our screenshot fills full width; put annotation BELOW the screenshot
annot_y = scr_y + scr_h + 30
d.text((PAD, annot_y),
       "↑  An AI told me I had no case. It was right.",
       font=f(28, ITAL), fill=DIM)

# BOTTOM — byline + small CTA
byline_y = H - 130
d.line([(PAD, byline_y), (PAD + 60, byline_y)], fill=ORANGE, width=3)
d.text((PAD, byline_y + 18), "Mohd Bilal", font=f(34, BOLD), fill=FG)
d.text((PAD, byline_y + 65), "Full story in caption ↓", font=f(26, ITAL), fill=DIM)

img.save(OUT / "hero-v1.jpg", quality=92, optimize=True)


# ---------- ALTERNATIVE: STRONGER VARIATION ----------
# Same idea but the hook is in HUGE display type and the screenshot is smaller, treated as evidence
img2 = Image.new("RGB", (W, H), BG)
d2 = ImageDraw.Draw(img2)

# Massive hook
big = f(110, BOLD)
d2.text((PAD, 100), "I tried to sue", font=big, fill=FG)
d2.text((PAD, 220), "Anthropic.", font=big, fill=FG)

# Pause beat
d2.text((PAD, 380), "Then their AI told me", font=f(46, REG), fill=DIM)
d2.text((PAD, 430), "I had no case.", font=f(46, ITAL), fill=ORANGE)

# Smaller "evidence" screenshot, treated like a court exhibit
ev_w = 720
ev_scale = ev_w / cw
ev_h = int(ch * ev_scale)
ev = crop.resize((ev_w, ev_h), Image.LANCZOS)
enh2 = ImageEnhance.Brightness(ev)
ev = enh2.enhance(0.88)

# Limit height (might be too tall)
max_ev_h = 540
if ev_h > max_ev_h:
    new_w = int(ev_w * max_ev_h / ev_h)
    ev = ev.resize((new_w, max_ev_h), Image.LANCZOS)
    ev_w = new_w
    ev_h = max_ev_h

ev_x = (W - ev_w) // 2
ev_y = 560
img2.paste(ev, (ev_x, ev_y))
d2.rectangle([(ev_x - 2, ev_y - 2), (ev_x + ev_w + 2, ev_y + ev_h + 2)],
             outline=(70, 70, 70), width=2)

# "Exhibit A" type label
d2.text((ev_x, ev_y - 38), "EXHIBIT A — screenshot, unedited", font=f(20, REG, ), fill=DIM)

# Byline at bottom
bl_y = H - 120
d2.line([(PAD, bl_y), (PAD + 60, bl_y)], fill=ORANGE, width=3)
d2.text((PAD, bl_y + 16), "Mohd Bilal", font=f(32, BOLD), fill=FG)
d2.text((PAD, bl_y + 58), "Full story below ↓", font=f(24, ITAL), fill=DIM)

img2.save(OUT / "hero-v2.jpg", quality=92, optimize=True)


# ---------- A THIRD: PURE TYPOGRAPHIC POSTER (no screenshot, screenshot lives in caption/comments) ----------
img3 = Image.new("RGB", (W, H), BG)
d3 = ImageDraw.Draw(img3)

# Centered, magazine-cover energy
title_lines = ["I asked an AI", "if I could", "sue its makers."]
y3 = 200
for line in title_lines:
    tf = f(108, BOLD)
    tw = d3.textlength(line, font=tf)
    d3.text(((W - tw) / 2, y3), line, font=tf, fill=FG)
    y3 += 130

# Pause
y3 += 60
quote_lines = ['"Short answer: no.', 'No damages, no breach,', 'no case."']
for line in quote_lines:
    qf = f(48, ITAL)
    tw = d3.textlength(line, font=qf)
    d3.text(((W - tw) / 2, y3), line, font=qf, fill=ORANGE)
    y3 += 64

# Closer
y3 += 60
closer = "— Claude (Opus 4.7)"
cf = f(32, REG)
tw = d3.textlength(closer, font=cf)
d3.text(((W - tw) / 2, y3), closer, font=cf, fill=DIM)

# Bottom byline centered
bf = f(24, REG)
mb = "Mohd Bilal  ·  linkedin.com/in/mohdbilal2000"
tw = d3.textlength(mb, font=bf)
d3.text(((W - tw) / 2, H - 80), mb, font=bf, fill=DIM)

img3.save(OUT / "hero-v3.jpg", quality=92, optimize=True)


# ---------- V4: FULL-BLEED SCREENSHOT WITH MOVIE-POSTER OVERLAY ----------
# The whole screenshot fills the canvas; bold hook text overlaid on a gradient at top
# Most arresting visual — looks like an Apple ad / movie poster

img4 = Image.new("RGB", (W, H), BG)

# Scale crop to fill width with some bleed
fb_w = W
fb_scale = fb_w / cw
fb_h = int(ch * fb_scale)
fb = crop.resize((fb_w, fb_h), Image.LANCZOS)

# Darken slightly for text legibility
fb = ImageEnhance.Brightness(fb).enhance(0.78)

# Place screenshot — anchor near top so the key text is visible
fb_y = 320  # leave room at top for hook
if fb_y + fb_h < H:
    img4.paste(fb, (0, fb_y))
else:
    # If the screenshot is taller than the available space, crop it
    visible = H - fb_y
    fb_cropped = fb.crop((0, 0, fb_w, visible))
    img4.paste(fb_cropped, (0, fb_y))

# Gradient overlay at top for hook legibility
grad = Image.new("RGBA", (W, 400), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
for i in range(400):
    alpha = int(255 * (1 - i / 400) ** 1.3)
    gd.line([(0, i), (W, i)], fill=(20, 20, 20, alpha))
img4_rgba = img4.convert("RGBA")
img4_rgba.alpha_composite(grad, (0, 0))

# Also a smaller gradient at bottom for byline
grad2 = Image.new("RGBA", (W, 280), (0, 0, 0, 0))
gd2 = ImageDraw.Draw(grad2)
for i in range(280):
    alpha = int(255 * (i / 280) ** 1.3)
    gd2.line([(0, i), (W, i)], fill=(20, 20, 20, alpha))
img4_rgba.alpha_composite(grad2, (0, H - 280))

img4 = img4_rgba.convert("RGB")
d4 = ImageDraw.Draw(img4)

# Huge poster hook at top
d4.text((PAD, 100), "I tried to sue", font=f(82, BOLD), fill=FG)
d4.text((PAD, 195), "Anthropic.", font=f(82, BOLD), fill=FG)

# Tagline at the bottom
d4.text((PAD, H - 200), "Their own AI", font=f(46, ITAL), fill=FG)
d4.text((PAD, H - 145), "talked me out of it.", font=f(46, ITAL), fill=ORANGE)

# Byline
d4.text((PAD, H - 75), "— Mohd Bilal · full story below", font=f(22, REG), fill=DIM)

img4.save(OUT / "hero-v4.jpg", quality=92, optimize=True)

print("Generated hero options:")
for p in sorted(OUT.glob("*.jpg")):
    print(f"  {p}  ({p.stat().st_size // 1024} KB)")
