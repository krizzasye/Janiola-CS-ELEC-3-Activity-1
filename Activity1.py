from PIL import Image, ImageDraw, ImageFont

# Create a blank image (white background)
width, height = 500, 700
image = Image.new("RGB", (width, height), "white")
draw = ImageDraw.Draw(image)

center_x = width // 2
trophy_top = 120

# --- Trophy Cup (polygon bowl, GOLD) ---
cup_points = [
    (center_x - 120, trophy_top + 40),
    (center_x - 100, trophy_top),
    (center_x + 100, trophy_top),
    (center_x + 120, trophy_top + 40),
    (center_x + 80, trophy_top + 150),
    (center_x - 80, trophy_top + 150)
]
draw.polygon(cup_points, fill="gold", outline="black")

# --- Trophy Stem (LONGER, GOLD) ---
stem_points = [
    (center_x - 40, trophy_top + 150),
    (center_x + 40, trophy_top + 150),
    (center_x + 40, trophy_top + 300),
    (center_x - 40, trophy_top + 300)
]
draw.polygon(stem_points, fill="gold", outline="black")

# --- Black Base ---
base_points = [
    (center_x - 120, trophy_top + 300),
    (center_x + 120, trophy_top + 300),
    (center_x + 120, trophy_top + 360),
    (center_x - 120, trophy_top + 360)
]
draw.polygon(base_points, fill="black", outline="black")

# --- Gray Bottom Base (extra layer under black base) ---
bottom_base_points = [
    (center_x - 150, trophy_top + 360),  # wider than black base
    (center_x + 150, trophy_top + 360),
    (center_x + 130, trophy_top + 400),
    (center_x - 130, trophy_top + 400)
]
draw.polygon(bottom_base_points, fill="gray", outline="black")

# --- Add text (fit inside black base, handle newlines) ---
engraving = "CCIS Phantoms\n2nd Placer"
lines = engraving.split("\n")

try:
    font_size = 26
    font_text = ImageFont.truetype("arial.ttf", font_size)
except:
    font_text = ImageFont.load_default()
    font_size = 20

max_width = 240
max_height = 60

while True:
    line_widths = [draw.textbbox((0, 0), line, font=font_text)[2] for line in lines]
    max_line_width = max(line_widths)
    total_height = len(lines) * (font_size + 2)

    if (max_line_width <= max_width and total_height <= max_height) or font_size <= 10:
        break
    font_size -= 2
    font_text = ImageFont.truetype("arial.ttf", font_size)

start_y = trophy_top + 300 + (max_height - total_height) // 2
for i, line in enumerate(lines):
    bbox = draw.textbbox((0, 0), line, font=font_text)
    line_w = bbox[2] - bbox[0]
    x = center_x - line_w // 2
    y = start_y + i * (font_size + 2)
    draw.text((x, y), line, fill="white", font=font_text)

# --- Show and save ---
image.show()

