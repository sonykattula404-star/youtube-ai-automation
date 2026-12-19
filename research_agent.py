
import os
from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def research_agent():
    prompt = """
    You are a professional GTA 6 YouTube content researcher.

    Generate 5 interesting YouTube video ideas for GTA 6.

    Target audience: USA, UK, Canada and Australia.
    Content type: YouTube Shorts and long videos.
    Language: English.

    For every idea provide:
    1. Video topic
    2. Attention-grabbing hook
    3. Short video angle
    4. Long video angle
    5. Whether the topic is confirmed information,
       speculation or a rumour.

    Never present rumours as confirmed facts.
    Avoid inventing information.
    Make ideas exciting and original.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":
    print("GTA 6 RESEARCH AGENT STARTED!")
    print(research_agent())
