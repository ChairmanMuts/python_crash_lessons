from PIL import Image, ImageDraw, ImageFont
import math
import os

# ── CONFIG ────────────────────────────────────────────────────────────────────
W, H       = 1200, 600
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
SERIF_ITALIC_CANDIDATES = [
    "/Library/Fonts/Georgia Italic.ttf",
    "/System/Library/Fonts/Supplemental/Georgia Italic.ttf",
    "C:/Windows/Fonts/georgiai.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
]

bold_path   = find_font(SERIF_BOLD_CANDIDATES)
reg_path    = find_font(SERIF_REG_CANDIDATES)
italic_path = find_font(SERIF_ITALIC_CANDIDATES)

def load(path, size):
    if path:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()

def hex_points(cx, cy, r):
    return [
        (cx + r * math.cos(math.radians(60 * i + 30)),
         cy + r * math.sin(math.radians(60 * i + 30)))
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
font_tech = load(reg_path,  120)
font_ug   = load(reg_path,   50)

draw.text((TEXT_X, WORD_Y), "Muts", font=font_muts, fill=DARK_GREEN)
muts_bbox = draw.textbbox((TEXT_X, WORD_Y), "Muts", font=font_muts)

tech_x = muts_bbox[2] + 10
draw.text((tech_x, WORD_Y), "Tech", font=font_tech, fill=MID_GREEN)
tech_bbox = draw.textbbox((tech_x, WORD_Y), "Tech", font=font_tech)

ug_bbox = draw.textbbox((0, 0), "UG", font=font_ug)
ug_x = tech_bbox[2] + 16
ug_y = tech_bbox[3] - ug_bbox[3] + ug_bbox[1] - 6
draw.text((ug_x, ug_y), "UG", font=font_ug, fill=GRAY_DARK)

# ── SINCE 2025 ────────────────────────────────────────────────────────────────
font_since = load(reg_path, 32)
words      = [("— technology", DARK_GREEN), (" with", GRAY_DARK), (" purpose —", MID_GREEN)]
banner_y   = H - 48

# Measure total width
total_w = sum(draw.textbbox((0,0), w, font=font_since)[2] - draw.textbbox((0,0), w, font=font_since)[0] for w, _ in words)
since_x = (W - total_w) // 2
since_h = draw.textbbox((0,0), "Ag", font=font_since)[3]
since_y = tech_bbox[3] + (banner_y - tech_bbox[3] - since_h) // 2

# Draw each word in its color
x_cursor = since_x
for word, color in words:
    draw.text((x_cursor, since_y), word, font=font_since, fill=color)
    wb = draw.textbbox((0,0), word, font=font_since)
    x_cursor += wb[2] - wb[0]

# ── BOTTOM BANNER ─────────────────────────────────────────────────────────────
draw.rectangle([(0, banner_y), (W, H)], fill=DARK_GREEN)

font_wm = load(reg_path, 26)
wm_text = "© MutsTech UG  —  Since 2025"
wm_bbox = draw.textbbox((0, 0), wm_text, font=font_wm)
wm_w    = wm_bbox[2] - wm_bbox[0]
wm_h    = wm_bbox[3] - wm_bbox[1]
wm_x    = (W - wm_w) // 2
wm_y    = banner_y + (48 - wm_h) // 2
draw.text((wm_x, wm_y), wm_text, font=font_wm, fill=PALE_GREEN)

# ── SAVE ──────────────────────────────────────────────────────────────────────
img.save("mutstech_logo.png", quality=97)
print("Saved → mutstech_logo.png")
