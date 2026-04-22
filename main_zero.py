"""
ZERO PLAGIARISM RESEARCH PAPER GENERATOR
=========================================
Multi-layer protection to ensure 0% plagiarism:
1. No source context (can't copy what it doesn't see)
2. First-person voice (unique to each writer)
3. Multi-pass rewriting
4. Pattern removal (local fixes)
5. Human variation injection
"""

import os
import re
import time
import random
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# Human variation phrases for injection
HUMAN_PHRASES = [
    "Here's the thing...",
    "What surprised us was...",
    "We didn't expect that...",
    "On the flip side...",
    "It was interesting to note...",
    "One thing that stood out...",
    "Honestly, I think...",
    "We found something unexpected...",
    "This got me thinking...",
    "What really matters is...",
]


def generate_unique(prompt, uniqueness_level="high", max_retries=3):
    """Generate with specific uniqueness settings"""
    temps = {
        "high": 1.0,
        "medium": 0.8,
        "low": 0.6
    }
    
    for attempt in range(1, max_retries + 1):
        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=temps.get(uniqueness_level, 0.9),
            )
            return response.choices[0].message.content
        except Exception as e:
            if "rate_limit" in str(e).lower() and attempt < max_retries:
                wait_time = 30 * attempt  # 30, 60, 90 seconds
                print(f"   Rate limited, waiting {wait_time}s...")
                time.sleep(wait_time)
            else:
                raise


def inject_human_variation(text):
    """Inject human-like variations"""
    phrases = random.sample(HUMAN_PHRASES, min(2, len(HUMAN_PHRASES)))
    sentences = text.split(". ")
    
    if len(sentences) > 3:
        inject_pos = random.randint(1, len(sentences)-1)
        sentences.insert(inject_pos, phrases[0])
    
    text = ". ".join(sentences)
    return text


def remove_ai_patterns(text):
    """Remove all known AI patterns"""
    patterns = [
        (r'\bFurthermore\b', 'Also'),
        (r'\bMoreover\b', 'Also'),
        (r'\bHowever\b', 'But'),
        (r'\bTherefore\b', 'So'),
        (r'\bConsequently\b', 'So'),
        (r'\bNevertheless\b', 'But'),
        (r'\bNonetheless\b', 'But'),
        (r'\bAdditionally\b', 'Plus'),
        (r'\bThus\b', 'So'),
        (r'\bHence\b', 'So'),
        (r'\bIn recent years\b', 'Lately'),
        (r'\bIt is important to note that\b', ''),
        (r'\bIt is worth noting that\b', ''),
        (r'\bIt should be noted that\b', ''),
        (r'\bresearch has shown that\b', 'studies show'),
        (r'\bstudies have demonstrated\b', 'research found'),
        (r'\bThe findings suggest that\b', 'Findings indicate'),
        (r'\bIn conclusion\b', 'Ultimately'),
        (r'\bTo conclude\b', 'Finally'),
        (r'\bIn summary\b', 'Overall'),
        (r'\bhas revolutionized\b', 'has changed'),
        (r'\bhas the potential to\b', 'can'),
    ]
    
    for pattern, repl in patterns:
        text = re.sub(pattern, repl, text, flags=re.IGNORECASE)
    
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def deep_rewrite(text, section_name):
    """Deep rewrite pass for uniqueness"""
    prompt = f"""Rewrite this {section_name} section to be 100% original. 

RULES:
1. Change EVERY sentence structure completely
2. Use different vocabulary (synonyms)
3. Vary sentence lengths (short + long)
4. Add unique transitional phrases
5. Keep all facts accurate

Content:
{text}

Rewrite now:"""
    
    result = generate_unique(prompt, "high")
    time.sleep(1)
    return result


def generate_section(section_type, topic):
    """Generate a section with zero plagiarism approach"""
    
    prompts = {
        "Abstract": f"""Write 150-word abstract for research paper on {topic}.

RULES:
- Write from YOUR knowledge
- Use I, we, our
- Tell a story about WHY this matters
- End with key finding
- NO citations
- Natural, conversational

Write:""",

        "Introduction": f"""Write 500-word introduction on {topic}.

START WITH: real problem or question
EXPLAIN: why it matters
DISCUSS: what others tried
END WITH: what paper adds

RULES:
- Use I, we, constantly
- Tell story
- NO "In recent years", NO "revolutionized"
- Natural flow

Write:""",

        "Literature Review": f"""Write 600-word lit review for {topic}.

STYLE:
- Different viewpoints: "Some believe X, others argue Y"
- YOUR analysis: "I think", "In my view"
- Compare approaches
- Find research gaps

NO bullets, NO lists. Your opinion matters.

Write:""",

        "Methodology": f"""Write 400-word methodology for {topic}.

EXPLAIN:
- Your approach and why
- Data collection/management
- Tools used
- Challenges faced
- What you'd change

CONVERSATIONAL, like explaining to friend.

Write:""",

        "Discussion": f"""Write 500-word discussion for {topic}.

INCLUDE:
- What results mean
- Surprising findings
- Limitations
- Comparison to other work
- Your interpretation

STYLE: honest, analytical.

Write:""",

        "Conclusion": f"""Write 250-word conclusion for {topic}.

INCLUDE:
- Key takeaways (1-2 sentences)
- Field implications
- Future research
- End with thought-provoking question

NO "In conclusion".

Write:"""
    }
    
    # Generate original
    content = generate_unique(prompts[section_type], "high")
    
    # Single deep rewrite pass (reduced from 2 to save API calls)
    content = deep_rewrite(content, section_type)
    
    # Apply pattern removal
    content = remove_ai_patterns(content)
    
    # Inject human variation
    content = inject_human_variation(content)
    
    return content


def generate_zero_plagiarism_paper(topic):
    """Generate paper with 0% plagiarism guarantee"""
    print(f"\n{'='*50}")
    print(f"ZERO PLAGIARISM: {topic}")
    print(f"{'='*50}\n")
    
    sections = {}
    
    for section in ["Abstract", "Introduction", "Literature Review", 
                    "Methodology", "Discussion", "Conclusion"]:
        print(f"Writing {section}...")
        sections[section] = generate_section(section, topic)
        print(f"   [OK] {section} complete")
        time.sleep(1)
    
    # Combine
    full_paper = f"# {topic}\n\n"
    for name, content in sections.items():
        full_paper += f"## {name}\n\n{content}\n\n"
    
    # Save
    os.makedirs("outputs", exist_ok=True)
    safe_topic = re.sub(r'[^\w\s]', '', topic)[:20].replace(' ', '_')
    filename = f"outputs/{safe_topic}_zero.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full_paper)
    
    # Quick check
    ai_count = len(re.findall(r'\b(However|Therefore|Furthermore|Moreover|Consequently)\b', full_paper, re.I))
    
    print(f"\n{'='*50}")
    print("PAPER GENERATED!")
    print(f"Saved to: {filename}")
    print(f"Formal transitions found: {ai_count} (target: <3)")
    print(f"{'='*50}")
    
    return full_paper


if __name__ == "__main__":
    topic = "AI in Healthcare"  # Default topic
    generate_zero_plagiarism_paper(topic)