import os
from PIL import Image, ImageDraw, ImageFont

def generate_default_logo():
    # Create an image with transparent background
    size = (512, 512)
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw circular gradient background (using concentric circles)
    center = (256, 256)
    max_radius = 230
    
    # Primary theme colors: linear interpolation from blue (#3b82f6) to indigo (#1d4ed8)
    for r in range(max_radius, 0, -1):
        # Calculate color ratio
        ratio = r / max_radius
        # Interpolate RGB
        # #3b82f6 is (59, 130, 246)
        # #1d4ed8 is (29, 78, 216)
        red = int(59 + (29 - 59) * (1 - ratio))
        green = int(130 + (78 - 130) * (1 - ratio))
        blue = int(246 + (216 - 246) * (1 - ratio))
        
        draw.ellipse(
            [center[0] - r, center[1] - r, center[0] + r, center[1] + r],
            fill=(red, green, blue, 255)
        )

    # Draw inner glowing ring
    draw.ellipse(
        [center[0] - 200, center[1] - 200, center[0] + 200, center[1] + 200],
        outline=(255, 255, 255, 40),
        width=8
    )

    # Draw the letters "S" and "C" (Smart Campus) inside the circle
    # Try using default font since system font path might vary
    try:
        # Check standard paths for a nice sans font
        font_paths = [
            "arial.ttf", 
            "C:\\Windows\\Fonts\\arial.ttf",
            "C:\\Windows\\Fonts\\SegoeUI.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        ]
        font = None
        for p in font_paths:
            if os.path.exists(p) or p == "arial.ttf":
                try:
                    font = ImageFont.truetype(p, 180)
                    break
                except:
                    continue
        if font is None:
            font = ImageFont.load_default()
    except Exception:
        font = ImageFont.load_default()

    # Draw letter S and C offset slightly for layered design
    # If standard font was loaded, draw text centered
    text = "AI"
    # Get text box size
    if hasattr(draw, 'textbbox'):
        bbox = draw.textbbox((0, 0), text, font=font)
        w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    else:
        # Fallback for older Pillow versions
        w, h = draw.textsize(text, font=font)
        
    x = (size[0] - w) / 2
    y = (size[1] - h) / 2 - 20  # slight adjustment for baseline
    
    # Draw dropshadow
    draw.text((x + 4, y + 4), text, fill=(15, 23, 42, 100), font=font)
    # Draw white text
    draw.text((x, y), text, fill=(255, 255, 255, 255), font=font)

    # Ensure output directory exists
    os.makedirs(os.path.dirname("assets/"), exist_ok=True)
    img.save("assets/logo.png", "PNG")
    print("Logo generated successfully at assets/logo.png")

if __name__ == "__main__":
    generate_default_logo()
