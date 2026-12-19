
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

W, H = 1920, 1080
OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)

def get_font(size):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(path, size)

def make_scene(text, number):
    img = Image.new("RGB", (W, H), (12, 15, 35))
    draw = ImageDraw.Draw(img)

    for y in range(H):
        ratio = y / H
        color = (
            int(15 + ratio * 30),
            int(12 + ratio * 5),
            int(40 + ratio * 35)
        )
        draw.line((0, y, W, y), fill=color)

    draw.rectangle((0, 0, W, 14), fill=(255, 90, 130))
    draw.rectangle((0, H-14, W, H), fill=(255, 90, 130))

    small = get_font(32)
    title = get_font(75)

    draw.text((100, 100), "GTA 6 • LEONIDA",
              font=small, fill=(255, 120, 160))

    words = text.split()
    lines = []
    current = ""

    for word in words:
        test = (current + " " + word).strip()
        if draw.textbbox((0, 0), test, font=title)[2] < W - 200:
            current = test
        else:
            lines.append(current)
            current = word

    if current:
        lines.append(current)

    y = 400 - len(lines) * 45

    for line in lines:
        draw.text((100, y), line, font=title, fill="white")
        y += 110

    draw.text((100, H-100), "LUXURY UNCOVERED",
              font=small, fill=(255, 120, 160))

    path = OUTPUT / f"long_scene_{number}.png"
    img.save(path)
    return path

def main():
    audio_path = OUTPUT / "gta6_long_voice.mp3"

    if not audio_path.exists():
        print("ERROR: Long voice file missing.")
        return

    audio = AudioFileClip(str(audio_path))
    duration = audio.duration

    scenes = [
        "THE RETURN OF VICE CITY",
        "FROM 2002 TO GTA 6",
        "WELCOME TO LEONIDA",
        "A WORLD OF COASTAL VIEWS",
        "THE NOSTALGIA FACTOR",
        "A NEW VISUAL GENERATION",
        "WHAT WE KNOW SO FAR",
        "THE FUTURE OF VICE CITY"
    ]

    scene_duration = duration / len(scenes)
    clips = []

    for i, scene in enumerate(scenes):
        print("CREATING SCENE:", scene)
        image_path = make_scene(scene, i)

        clip = ImageClip(str(image_path)).with_duration(scene_duration)
        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")
    video = video.with_audio(audio)

    output_path = OUTPUT / "gta6_long_video.mp4"

    video.write_videofile(
        str(output_path),
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )

    audio.close()
    video.close()

    print("LONG VIDEO CREATED:", output_path)

if __name__ == "__main__":
    main()
