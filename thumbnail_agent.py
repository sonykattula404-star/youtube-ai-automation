from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path

OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)

W, H = 1280, 720

def get_font(size):
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(font_path, size)

def create_thumbnail():
    print("CREATING GTA 6 THUMBNAIL...")

    img = Image.new("RGB", (W, H))
    draw = ImageDraw.Draw(img)

    # Cinematic gradient background
    for y in range(H):
        ratio = y / H
        color = (
            int(10 + ratio * 25),
            int(12 + ratio * 8),
            int(35 + ratio * 55)
        )
        draw.line((0, y, W, y), fill=color)

    # Neon pink and blue lighting
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    glow_draw.ellipse((750, 100, 1350, 700), fill=(255, 40, 130, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(100))
    img = Image.alpha_composite(img.convert("RGBA"), glow)
    draw = ImageDraw.Draw(img)

    # Top label
    draw.text(
        (65, 55),
        "LUXURY UNCOVERED",
        font=get_font(28),
        fill=(255, 110, 170)
    )

    # Main headline
    draw.text(
        (65, 210),
        "VICE CITY",
        font=get_font(105),
        fill="white",
        stroke_width=3,
        stroke_fill=(20, 10, 35)
    )

    draw.text(
        (65, 330),
        "THEN vs NOW",
        font=get_font(78),
        fill=(255, 90, 160),
        stroke_width=2,
        stroke_fill=(20, 10, 35)
    )

    # Bottom label
    draw.rounded_rectangle(
        (65, 550, 460, 620),
        radius=15,
        fill=(255, 60, 135)
    )

    draw.text(
        (90, 565),
        "GTA 6 EXPLAINED",
        font=get_font(30),
        fill="white"
    )

    # Border
    draw.rectangle(
        (0, 0, W-1, H-1),
        outline=(255, 80, 150),
        width=8
    )

    output_path = OUTPUT / "gta6_thumbnail.png"
    img.convert("RGB").save(output_path, quality=95)

    print("THUMBNAIL CREATED:", output_path)

if __name__ == "__main__":
    create_thumbnail()