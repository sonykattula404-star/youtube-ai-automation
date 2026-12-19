import os
from pathlib import Path
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

OUTPUT = Path("output")

def seo_agent():
    print("READING GTA 6 SCRIPTS...")

    shorts = (OUTPUT / "gta6_shorts_script.txt").read_text(encoding="utf-8")
    long_video = (OUTPUT / "gta6_long_script.txt").read_text(encoding="utf-8")

    prompt = f"""
You are an expert YouTube SEO strategist.

Create SEO metadata for a GTA 6 gaming channel
targeting viewers in USA, UK, Canada and Australia.

SHORTS SCRIPT:
{shorts}

LONG VIDEO SCRIPT:
{long_video}

Generate:

1. Best YouTube Shorts title (under 60 characters).
2. Best long-video title (under 70 characters).
3. SEO-friendly long-video description.
4. Separate Shorts description.
5. 15 relevant YouTube tags.
6. 5 relevant hashtags.
7. A pinned comment to encourage discussion.

Rules:
- Use natural English.
- Make titles engaging, not misleading.
- Never present rumours as confirmed facts.
- Do not invent GTA 6 features.
- Optimize for relevant search terms.
- Return clean, clearly labelled sections.
"""

    print("GENERATING YOUTUBE SEO...")

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    result = response.text

    (OUTPUT / "gta6_seo_metadata.txt").write_text(
        result,
        encoding="utf-8"
    )

    print("\nSEO METADATA CREATED!")
    print(result)

if __name__ == "__main__":
    seo_agent()