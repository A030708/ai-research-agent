import os
import re
from dotenv import load_dotenv
from google import genai
from tools.zero_plagiarism import apply_zero_plagiarism

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

prompt = """Write 150-word abstract about AI in Healthcare.
Use I, we. Tell story why matters. End with key finding.
No citations. Conversational style."""

try:
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
        config={'temperature': 1.0}
    )
    content = response.text
    print("=== RAW ===")
    print(content[:500])
    
    fixed = apply_zero_plagiarism(content)
    print("\n=== FIXED ===")
    print(fixed[:500])
    
    # Save
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/test_abstract.txt", "w", encoding="utf-8") as f:
        f.write(fixed)
    print("\nSaved!")
except Exception as e:
    print(f"Error: {e}")