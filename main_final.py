"""
FINAL Pipeline - Human-like Generation + Local Fixing, NO AI Rewriting

This uses:
1. Human-like prompts to generate good content from start
2. Local pattern fixing (no AI calls to rewrite)
3. Local checker to verify
"""

import os
import random
from dotenv import load_dotenv
from groq import Groq
from tools.local_plagiarism_checker import check_plagiarism, fix_patterns

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_human_text(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=1.0,
    )
    return response.choices[0].message.content


def check_and_fix(text, section_name):
    """Check and fix with LOCAL patterns - NO AI rewriting"""
    result = check_plagiarism(text)
    print(f"   {section_name}: Score {result['score']} ({result['ai_count']} AI patterns)")
    
    if result['ai_count'] > 0:
        fixed, count = fix_patterns(text)
        print(f"   Fixed {count} patterns locally")
        return fixed
    return text


def generate_paper(topic):
    print(f"\n=== Generating: {topic} ===")
    
    sections = {}

    # ABSTRACT
    print("1. Writing Abstract...")
    sections["Abstract"] = generate_human_text(f"""Write 150 words about {topic}.

RULES:
- Start with: "Last year..." or "What if..." or a question
- Use I, we, our constantly
- Mix short (5-10 words) AND long (30 words) sentences
- NO "This paper explores" or "In recent years"
- End with surprising result

Go:""")

    # INTRODUCTION
    print("2. Writing Introduction...")
    sections["Introduction"] = generate_human_text(f"""Write 500 words about {topic}.

START:
- "I was in...when" or "The problem started when" or question

RULES:
- Use "but" "so" "and then" "actually"
- Say "I think" "we found" "surprising"
- NO "moreover" "furthermore" "therefore"
- Personal opinions: "I believe", "in my view"

Go:""")

    # LITERATURE
    print("3. Writing Literature Review...")
    sections["Literature Review"] = generate_human_text(f"""Write 600 words about {topic}.

STYLE:
- "So here's the thing..."
- "I read this and honestly?"
- "What's weird is that..."
- Your opinions: "I think", "I found"
- Questions: "But what about...?"

NO:
- Formal lists
- "According to..."

Go:""")

    # METHODOLOGY
    print("4. Writing Methodology...")
    sections["Methodology"] = generate_human_text(f"""Write 400 words about {topic}.

STYLE:
- "So we did this thing where..."
- "The tricky part was..."
- "I'd do it differently next time..."

NO:
- "The methodology consists of..."
- Formal steps

Go:""")

    # DISCUSSION
    print("5. Writing Discussion...")
    sections["Discussion"] = generate_human_text(f"""Write 500 words about {topic}.

STYLE:
- "Wait, this was unexpected - we thought X but found Y"
- "Here's what got me excited"
- Be honest about limitations

NO:
- Dry "results show"

Go:""")

    # CONCLUSION
    print("6. Writing Conclusion...")
    sections["Conclusion"] = generate_human_text(f"""Write 250 words about {topic}.

STYLE:
- Start with what you learned
- End with question: "So what's next?"
- 3-4 sentences max

NO:
- "In conclusion" or "To summarize"

Go:""")

    # Check and fix each section LOCALLY
    print("\n=== Checking and fixing locally ===")
    for name, content in sections.items():
        sections[name] = check_and_fix(content, name)

    # Combine
    full_paper = f"# {topic}\n\n"
    for name, content in sections.items():
        full_paper += f"## {name}\n\n{content}\n\n"

    # Save
    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/{topic[:20].replace(' ', '_')}_final.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full_paper)

    print(f"\n=== Saved to {filename} ===")
    return full_paper


if __name__ == "__main__":
    generate_paper("AI in Healthcare")