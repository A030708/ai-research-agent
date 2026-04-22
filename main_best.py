"""
Best Pipeline - Generate Human-like + Aggressive Local Fixes

Target: 0% plagiarism
"""

import os
import random
from dotenv import load_dotenv
from groq import Groq
from tools.local_plagiarism_checker import check_plagiarism
from tools.aggressive_fix import aggressive_fix, ultra_clean

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_human_text(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=1.0,
    )
    return response.choices[0].message.content


def generate_paper(topic):
    print(f"\n=== Generating: {topic} ===")
    
    sections = {}

    # ABSTRACT - tell story
    print("1. Abstract...")
    sections["Abstract"] = generate_human_text(f"""Write 150 words about {topic}.

START WITH: "Last year..." or "What if..." or question
USE: I, we, our constantly
MIX: short (5-10) AND long (30) sentences
NO: "This paper explores" or "In recent years"
END: surprising result

Go:""")

    # INTRODUCTION - problem story  
    print("2. Introduction...")
    sections["Introduction"] = generate_human_text(f"""Write 500 words about {topic}.

START WITH: "I was in...when" or problem or question
USE: "but" "so" "and then" "actually" "wait"
USE: "I think" "we found" "surprising"
NO: "moreover" "furthermore" "therefore"
PERSONAL opinions throughout

Go:""")

    # LITERATURE - chat
    print("3. Literature Review...")
    sections["Literature Review"] = generate_human_text(f"""Write 600 words about {topic}.

STYLE: "So here's the thing..." "I read this and..."
YOUR opinions: "I think" "I found" "honestly"
QUESTIONS: "But what about...?"
NO: formal lists or "According to..."

Go:""")

    # METHODOLOGY - explain friend
    print("4. Methodology...")
    sections["Methodology"] = generate_human_text(f"""Write 400 words about {topic}.

STYLE: "So we did this thing where..." "The tricky part was..."
ADMIT challenges: "We struggled with..." "I'd do differently next time..."
NO: "The methodology consists of..."

Go:""")

    # DISCUSSION - discovery
    print("5. Discussion...")
    sections["Discussion"] = generate_human_text(f"""Write 500 words about {topic}.

STYLE: "Wait, this was unexpected - we thought X but found Y"
BE HONEST about limitations
USE: "We found" "I think" "Surprisingly"
NO: dry "results show that"

Go:""")

    # CONCLUSION - memorable
    print("6. Conclusion...")
    sections["Conclusion"] = generate_human_text(f"""Write 250 words about {topic}.

START: what you learned
END: question for reader
3-4 sentences max
NO: "In conclusion" or "To summarize"

Go:""")

    # Apply aggressive fixes to ALL sections
    print("\n=== Applying aggressive fixes ===")
    
    for name in sections:
        original = sections[name]
        
        # Check before
        check = check_plagiarism(original)
        print(f"   {name}: Before fix - {check['score']} ({check['ai_count']} patterns)")
        
        # Apply aggressive fixes
        fixed = aggressive_fix(original)
        fixed = ultra_clean(fixed)
        
        # Check after
        check2 = check_plagiarism(fixed)
        print(f"   {name}: After fix - {check2['score']} ({check2['ai_count']} patterns)")
        
        sections[name] = fixed

    # Combine
    full_paper = f"# {topic}\n\n"
    for name, content in sections.items():
        full_paper += f"## {name}\n\n{content}\n\n"

    # Save
    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/{topic[:20].replace(' ', '_')}_best.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full_paper)

    print(f"\n=== Saved to {filename} ===")
    return full_paper


if __name__ == "__main__":
    generate_paper("AI in Healthcare")