from PIL import Image, ImageDraw, ImageFont
import math
import os

# ── CONFIG ────────────────────────────────────────────────────────────────────
W, H       = 1200, 600  # slightly taller for better layout
DARK_GREEN = (15, 110, 86)
MID_GREEN  = (29, 158, 117)
PALE_GREEN = (225, 245, 238)
GRAY_DARK  = (40, 40, 40)

# ── FONT LOADING ──────────────────────────────────────────────────────────────
def find_font(candidates):
    for p in candidates:
        if os.path.isfile(p):
            return p
    return None

SERIF_BOLD_CANDIDATES = [
    "/Library/Fonts/Georgia Bold.ttf",
    "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
    "C:/Windows/Fonts/georgiab.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
]
SERIF_REG_CANDIDATES = [
    "/Library/Fonts/Georgia.ttf",
    "/System/Library/Fonts/Supplemental/Georgia.ttf",
    "C:/Windows/Fonts/georgia.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
]

bold_path = find_font(SERIF_BOLD_CANDIDATES)
reg_path  = find_font(SERIF_REG_CANDIDATES)

def load(path, size):
    if path:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()

# ── SHAPE HELPERS ─────────────────────────────────────────────────────────────
def hex_points(cx, cy, r):
    return [
        (
            cx + r * math.cos(math.radians(60 * i + 30)),
            cy + r * math.sin(math.radians(60 * i + 30)),
        )
        for i in range(6)
    ]

# ── CREATE IMAGE ──────────────────────────────────────────────────────────────
img  = Image.new("RGB", (W, H), (255, 255, 255))
draw = ImageDraw.Draw(img)

# ── HEX MARK ─────────────────────────────────────────────────────────────────
HEX_CX, HEX_CY = 240, 260

draw.polygon(hex_points(HEX_CX, HEX_CY, 145), fill=DARK_GREEN)
draw.polygon(hex_points(HEX_CX, HEX_CY, 120), fill=MID_GREEN)

font_m = load(bold_path, 150)
m_bbox = draw.textbbox((0, 0), "M", font=font_m)

m_x = HEX_CX - (m_bbox[2] - m_bbox[0]) // 2 - m_bbox[0]
m_y = HEX_CY - (m_bbox[3] - m_bbox[1]) // 2 - m_bbox[1] - 6

draw.text((m_x, m_y), "M", font=font_m, fill=PALE_GREEN)

# ── WORDMARK ──────────────────────────────────────────────────────────────────
TEXT_X = HEX_CX + 180
WORD_Y = 180

font_muts = load(bold_path, 120)
font_tech = load(reg_path, 120)
font_ug   = load(reg_path, 50)
font_tag  = load(bold_path, 70)  # bold + large for readability

# Draw "Muts"
draw.text((TEXT_X, WORD_Y), "Muts", font=font_muts, fill=DARK_GREEN)
muts_bbox = draw.textbbox((TEXT_X, WORD_Y), "Muts", font=font_muts)

# Draw "Tech"
tech_x = muts_bbox[2] + 10
draw.text((tech_x, WORD_Y), "Tech", font=font_tech, fill=MID_GREEN)
tech_bbox = draw.textbbox((tech_x, WORD_Y), "Tech", font=font_tech)

# Draw "UG"
ug_bbox = draw.textbbox((0, 0), "UG", font=font_ug)
ug_x = tech_bbox[2] + 16
ug_y = tech_bbox[3] - ug_bbox[3] + ug_bbox[1] - 6

draw.text((ug_x, ug_y), "UG", font=font_ug, fill=GRAY_DARK)

# ── TAGLINE (CENTERED + PROMINENT) ────────────────────────────────────────────
tagline = "technology with purpose"

tag_bbox = draw.textbbox((0, 0), tagline, font=font_tag)
tag_width = tag_bbox[2] - tag_bbox[0]

# Center under full logo
tag_x = (W - tag_width) // 2
tag_y = tech_bbox[3] + 40

draw.text((tag_x, tag_y), tagline, font=font_tag, fill=GRAY_DARK)

# ── SAVE ──────────────────────────────────────────────────────────────────────
img.save("mutstech_logo.png", quality=97)
print("Saved → mutstech_logo.png")