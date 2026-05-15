"""Final hero: 'Chat paused' overlay as evidence, Anthropic as the villain."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
from pathlib import Path

W, H = 1080, 1350  # 4:5
BG = (18, 18, 18)
FG = (240, 236, 228)
DIM = (160, 154, 146)
ORANGE = (217, 119, 87)
RED = (220, 100, 90)
PAD = 80

REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
ITAL = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

ROOT = Path("/home/user/personal")
OUT = ROOT / "hero"
OUT.mkdir(exist_ok=True)
SCREENSHOT_DIR = Path("/root/.claude/uploads/3be980fd-62c6-4068-b4e5-da79dc544483")


def f(size, path=BOLD):
    return ImageFont.truetype(path, size)


# Source: 4414ac02 has the cleanest "Chat paused" overlay
src = Image.open(SCREENSHOT_DIR / "4414ac02-1000260607.jpg").convert("RGB")

# Probe to find exact bounds of "Chat paused" dialog
# Native 1220x2712. The dialog occupies the lower portion.
# Crop tight: just the dialog with title + body + both buttons
crop = src.crop((0, 1280, 1220, 2300))
cw, ch = crop.size  # 1220 x 1020

# Scale to fit width
target_w = W - 2 * PAD
scale = target_w / cw
scr_w = target_w
scr_h = int(ch * scale)
scr = crop.resize((scr_w, scr_h), Image.LANCZOS)


# ---------- HERO: "CHAT PAUSED" AS EVIDENCE ----------
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# HOOK at top — accusatory, specific
hook_y = 90
d.text((PAD, hook_y), "Anthropic blocked my chat.", font=f(64, BOLD), fill=FG)

# Sub-hook — the absurdity
d.text((PAD, hook_y + 90), "For asking about a vaccine.", font=f(46, ITAL), fill=ORANGE)

# Thin divider
d.line([(PAD, hook_y + 175), (W - PAD, hook_y + 175)], fill=(60, 60, 60), width=1)

# Caption above evidence
d.text((PAD, hook_y + 200), "EXHIBIT A — actual screenshot", font=f(22, SANS_BOLD), fill=DIM)

# Screenshot as evidence
scr_y = hook_y + 240
img.paste(scr, (PAD, scr_y))

# Thin border to frame
d.rectangle([(PAD - 1, scr_y - 1), (PAD + scr_w, scr_y + scr_h)],
            outline=(50, 50, 50), width=1)

# Closer / kicker at bottom
closer_y = scr_y + scr_h + 40
d.text((PAD, closer_y), "Their own AI later told me", font=f(28, REG), fill=DIM)
d.text((PAD, closer_y + 38), "the filter shouldn't have done that.", font=f(28, ITAL), fill=FG)

# Byline — bottom corner, small but present
d.line([(PAD, H - 75), (PAD + 60, H - 75)], fill=ORANGE, width=2)
d.text((PAD, H - 60), "Mohd Bilal  ·  full story below ↓", font=f(22, REG), fill=DIM)

img.save(OUT / "hero-final.jpg", quality=92, optimize=True)
print(f"Hero: {OUT / 'hero-final.jpg'} ({(OUT / 'hero-final.jpg').stat().st_size // 1024} KB)")
