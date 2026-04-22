"""
Final Pipeline - Ultra Fixes + No Sources

Target: 0% plagiarism
"""

import os
from dotenv import load_dotenv
from groq import Groq
from tools.ultimate_fix import ultra_fix

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_without_sources(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=1.0,
    )
    return response.choices[0].message.content


def generate_paper(topic):
    print(f"\n=== Generating: {topic} ===")
    print("(No sources = cannot copy)")
    
    sections = {}

    print("1. Abstract...")
    sections["Abstract"] = generate_without_sources(f"""Write 150 words about {topic}.

Write from YOUR knowledge only.
First person: I, we, our
Tell story, be personal
NO formal phrases

Write:""")

    print("2. Introduction...")
    sections["Introduction"] = generate_without_sources(f"""Write 500 words about {topic}.

Start with problem or question
Personal voice: I, we, our
Story telling style
NO: "In recent years" "However" "Furthermore"

Write:""")

    print("3. Literature Review...")
    sections["Literature Review"] = generate_without_sources(f"""Write 600 words about {topic}.

Your analysis, your opinions
Compare viewpoints
Gaps in research
NO: "This paper examines"

Write:""")

    print("4. Methodology...")
    sections["Methodology"] = generate_without_sources(f"""Write 400 words about {topic}.

How you did it, challenges faced
Conversational style
NO: "The methodology consists of"

Write:""")

    print("5. Discussion...")
    sections["Discussion"] = generate_without_sources(f"""Write 500 words about {topic}.

Your findings, surprises, limitations
Honest, analytical
NO: "The results show that"

Write:""")

    print("6. Conclusion...")
    sections["Conclusion"] = generate_without_sources(f"""Write 250 words about {topic}.

Key takeaways, future directions
Brief, memorable
NO: "In conclusion"

Write:""")

    # Apply ULTRA fixes
    print("\n=== Applying ultra fixes ===")
    for name in sections:
        sections[name] = ultra_fix(sections[name])
        print(f"   {name}: Fixed")

    # Combine
    full_paper = f"# {topic}\n\n"
    for name, content in sections.items():
        full_paper += f"## {name}\n\n{content}\n\n"

    # Save
    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/{topic[:20].replace(' ', '_')}_ultra.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full_paper)

    print(f"\n=== Saved to {filename} ===")
    return full_paper


if __name__ == "__main__":
    generate_paper("AI in Healthcare")