
import os
from google import genai
from research_agent import research_agent

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def script_agent():
    print("RESEARCHING GTA 6 TOPICS...")

    ideas = research_agent()

    print("AI SELECTING THE BEST TOPIC...")
    
    prompt = f"""
    You are an expert GTA 6 YouTube scriptwriter.

    Here are the research ideas:
    {ideas}

    Automatically select the best topic for audience interest,
    factual reliability and viral potential.

    Do not ask the user to select a topic.
    Do not present rumours as confirmed facts.

    Create:

    1. YOUTUBE SHORTS SCRIPT:
    - English language
    - 45 to 60 seconds
    - Powerful first 3-second hook
    - Interesting narration
    - Strong ending

    2. LONG VIDEO SCRIPT:
    - English language
    - Around 5 minutes
    - Strong introduction
    - Detailed narration
    - Engaging storytelling
    - Ending and subscribe call-to-action

    Also provide:
    - Selected topic
    - Suggested video title
    - Visual suggestions for each section

    Make the content original and engaging.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":
    print(script_agent())
