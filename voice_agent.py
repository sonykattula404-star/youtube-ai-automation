
import asyncio
import re
from pathlib import Path
import edge_tts

VOICE = "en-US-AndrewNeural"

def extract_section(text, start, end):
    pattern = re.escape(start) + r"(.*?)" + re.escape(end)
    match = re.search(pattern, text, re.S | re.I)
    return match.group(1).strip() if match else ""

def clean_audio(text):
    text = re.sub(r"(?i)Audio\s*\(Voiceover\)\s*:", "", text)
    text = re.sub(r"(?i)Audio\s*:", "", text)
    text = re.sub(r"\*+", "", text)
    text = re.sub(r"(?m)^\s*[-•]+\s*$", "", text)
    text = re.sub(r"(?m)^\s*---+\s*$", "", text)
    text = re.sub(r"\([^)]*Note:.*?\)", "", text, flags=re.I | re.S)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

async def create_voice(text, filename):
    if len(text) < 100:
        print("ERROR: Script is too short:", filename)
        return False

    communicate = edge_tts.Communicate(
        text,
        VOICE,
        rate="+5%"
    )

    await communicate.save(filename)
    print("CREATED:", filename)
    return True

async def main():
    source = Path("output/gta6_voice_script.txt")

    if not source.exists():
        print("ERROR: Existing script file not found.")
        return

    text = source.read_text(encoding="utf-8")

    shorts = extract_section(
        text,
        "C. Corrected YouTube Shorts Script",
        "D. Corrected Long Video Script"
    )

    long_video = extract_section(
        text,
        "D. Corrected Long Video Script",
        "E. Suggested Title"
    )

    shorts = clean_audio(shorts)
    long_video = clean_audio(long_video)

    Path("output").mkdir(exist_ok=True)

    Path("output/gta6_shorts_script.txt").write_text(
        shorts, encoding="utf-8"
    )

    Path("output/gta6_long_script.txt").write_text(
        long_video, encoding="utf-8"
    )

    print("SHORTS SCRIPT LENGTH:", len(shorts))
    print("LONG SCRIPT LENGTH:", len(long_video))

    if len(shorts) < 100 or len(long_video) < 100:
        print("ERROR: Script extraction incomplete.")
        return

    print("\nGENERATING SHORTS VOICE...")
    a = await create_voice(
        shorts, "output/gta6_shorts_voice.mp3"
    )

    print("\nGENERATING LONG VIDEO VOICE...")
    b = await create_voice(
        long_video, "output/gta6_long_voice.mp3"
    )

    if a and b:
        print("\nBOTH VOICE FILES CREATED SUCCESSFULLY!")

if __name__ == "__main__":
    asyncio.run(main())
