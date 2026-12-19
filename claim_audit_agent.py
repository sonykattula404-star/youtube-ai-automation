
import os
from google import genai
from script_agent import script_agent

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def claim_audit_agent():
    print("GENERATING SCRIPT...")
    script = script_agent()

    print("\nCHECKING UNVERIFIED CLAIMS...")

    prompt = f"""
You are a strict fact-checking editor for a GTA 6 YouTube channel.

Review this script:
{script}

IMPORTANT RULES:
1. Do not assume a claim is true just because it sounds realistic.
2. Do not invent Rockstar statements, patents, leaks or sources.
3. Flag claims about NPC AI, physics, gameplay mechanics,
   map size and unreleased features unless reliable evidence is provided.
4. Separate directly observable trailer details from speculation.
5. Remove unsupported claims instead of presenting them as facts.
6. Keep the script exciting and engaging.
7. Clearly label any remaining speculation.
8. Do not claim you checked live sources.

Return:
A. Claims that need external verification.
B. Claims removed or rewritten.
C. Corrected YouTube Shorts script.
D. Corrected long video script.
E. Suggested title.

SCRIPT:
{script}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":
    print("\nCLAIM AUDIT REPORT")
    print(claim_audit_agent())
