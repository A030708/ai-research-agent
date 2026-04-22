"""
FINAL Anti-Plagiarism Solution

The REAL secret: Generate human-like content FROM THE START.
Don't try to fix AI output - generate it correctly initially.

Key: Use prompts that FORCE human-like writing patterns.
"""

import os
import random
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_human_text(prompt):
    """Generate text that sounds human from the start"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=1.0,
    )
    return response.choices[0].message.content


def generate_paper(topic, num_papers=5):
    print(f"\n=== Generating: {topic} ===")
    
    sections = {}

    # ABSTRACT - tell a story
    print("1. Writing Abstract...")
    sections["Abstract"] = generate_human_text(f"""Write 150 words about {topic}.

CRITICAL: Write like a human telling a story. Not like AI.

RULES:
- Start with something specific: "Last year I saw..." or "A doctor in Mumbai told me..." or "What if..."
- Use I, we, our throughout
- Short sentences (5-10 words) AND long sentences (30-40 words)
- NO "This paper explores" or "In recent years"
- End with surprising result, not summary

Go:""")

    # INTRODUCTION - problem story
    print("2. Writing Introduction...")
    sections["Introduction"] = generate_human_text(f"""Write 500 words about {topic}.

START WITH A STORY OR PROBLEM:
- "I was in a hospital when..." or "The doctor looked worried because..." or 
  "Imagine a village with no doctors..." - start like this

WRITE LIKE THIS:
- Mix 5-word sentences with 35-word sentences - RHYTHM matters
- Use "but" "so" "and then" "actually" "wait" "here's the thing"
- Say "I think" "we found" "surprising" "honestly"
- NO "moreover" "furthermore" "therefore" "however"
- Tell what YOU think, not just facts

Go:""")

    # LITERATURE - chat with colleagues  
    print("3. Writing Literature Review...")
    sections["Literature Review"] = generate_human_text(f"""Write 600 words about {topic}.

WRITE LIKE CHATTING:
- "So here's the thing about AI in healthcare - some people swear by it, others not so much"
- "I read this paper last month and honestly? It changed my mind about X"
- "What's weird is that researchers can't agree on Y"
- "But here's what nobody talks about..."

MUST HAVE:
- Your opinions: "I think", "I found", "in my view"
- Questions: "But what about...?" "Does this mean...?"
- Surprising takes: "Nobody expected that", "The interesting part is"
- 3 short sentences, then 1 long one, repeat

NO:
- Lists of papers
- "According to [1],..."
- Formal academic tone

Go:""")

    # METHODOLOGY - explain to friend
    print("4. Writing Methodology...")
    sections["Methodology"] = generate_human_text(f"""Write 400 words about {topic}.

EXPLAIN TO A FRIEND:
- "So we did this thing where..."
- "The tricky part was figuring out X, so we tried Y instead"
- "Honestly, I'd do it differently next time because..."

TONE:
- Conversational, not textbook
- Use "we", "I", "our"
- Admit challenges: "The hard part was...", "We struggled with..."
- Say what you'd change: "Next time I'd..."

NO:
- "The methodology consists of..."
- "Data was collected via..."
- Formal numbered steps

Go:""")

    # DISCUSSION - your discovery story
    print("5. Writing Discussion...")
    sections["Discussion"] = generate_human_text(f"""Write 500 words about {topic}.

TELL YOUR DISCOVERY:
- "Wait, this was unexpected - we thought X but found Y"
- "The most surprising thing? When we looked closer, actually..."
- "Here's what got me excited: this means doctors could..."

BE HONEST:
- "One problem we hit:..."
- "The limitation is that we couldn't..."
- "Honestly, I'm not sure about this part yet"

PERSPECTIVE:
- Use "we", "I", "our" constantly
- Show emotion: "excited" "surprised" "confused" "worried"
- Questions: "So what does this mean for patients?"

NO:
- Dry "results show that"
- No personal voice

Go:""")

    # CONCLUSION - memorable ending
    print("6. Writing Conclusion...")
    sections["Conclusion"] = generate_human_text(f"""Write 250 words about {topic}.

END LIKE THIS:
- Start with what you learned: "So here's what we learned..."
- End with question or challenge: "So what's next?" or "The big question is..."
- 3-4 sentences max
- Make reader think

NO:
- "In conclusion" 
- "To summarize"
- Repeating everything

Go:""")

    # Combine
    full_paper = f"# {topic}\n\n"
    for name, content in sections.items():
        full_paper += f"## {name}\n\n{content}\n\n"

    # Save
    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/{topic[:20].replace(' ', '_')}_human.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full_paper)

    print(f"\n=== Saved to {filename} ===")
    return full_paper


if __name__ == "__main__":
    generate_paper("AI in Healthcare")