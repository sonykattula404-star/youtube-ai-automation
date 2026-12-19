import os
import requests
import base64
from pathlib import Path
from PIL import Image
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

W, H = 1920, 1080
OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)

ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")
API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")

SCENES = [
    "Cinematic aerial view of fictional Vice City, tropical Miami inspired city, neon skyline, sunset",
    "A luxurious coastal highway with exotic sports cars, palm trees, cinematic game environment",
    "A beautiful fictional tropical beach city at night, pink neon lights, glowing hotels",
    "A detailed cinematic view of a modern American coastal city, skyscrapers and ocean",
    "A dramatic fictional nightlife district, neon signs, sports cars and palm trees",
    "A cinematic aerial view of tropical islands, bridges, luxury buildings and turquoise water",
    "A realistic open world video game environment, busy coastal streets and dramatic lighting",
    "A spectacular neon-lit Vice City skyline at night, cinematic wide shot"
]

def generate_image(prompt, number):
    url = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/@cf/black-forest-labs/flux-1-schnell"

    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "prompt": prompt + ", high quality digital illustration, cinematic composition, 16:9, no text, no watermark",
        "steps": 4
    }

    print(f"Generating AI scene {number + 1}/8...")

    response = requests.post(url, headers=headers, json=payload, timeout=180)
    response.raise_for_status()

    data = response.json()
    image_data = base64.b64decode(data["result"]["image"])

    path = OUTPUT / f"gta6_visual_{number}.png"

    with open(path, "wb") as f:
        f.write(image_data)

    return path

def main():
    if not ACCOUNT_ID or not API_TOKEN:
        print("Cloudflare credentials missing!")
        return

    audio_path = OUTPUT / "gta6_long_voice.mp3"

    if not audio_path.exists():
        print("Long voice file missing!")
        return

    audio = AudioFileClip(str(audio_path))
    duration = audio.duration
    clips = []

    try:
        for i, prompt in enumerate(SCENES):
            image_path = generate_image(prompt, i)

            img = Image.open(image_path).convert("RGB")
            img = img.resize((W, H))
            img.save(image_path)

            clip = ImageClip(str(image_path)).with_duration(duration / len(SCENES))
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

        print("SUCCESS:", output_path)

        video.close()

    finally:
        audio.close()
        for clip in clips:
            clip.close()

if __name__ == "__main__":
    main()
