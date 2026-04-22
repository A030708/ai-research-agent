"""
ZERO PLAGIARISM GENERATOR - USING GEMINI
=========================================
Switched to Gemini to avoid Groq rate limits
"""

import os
import re
import time
import random
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


HUMAN_PHRASES = [
    "Here's the thing...",
    "What surprised us was...",
    "We didn't expect that...",
    "On the flip side...",
    "It was interesting to note...",
    "One thing that stood out...",
    "Honestly, I think...",
    "This got me thinking...",
]


def generate_with_gemini(prompt, max_retries=3):
    for attempt in range(1, max_retries + 1):
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt,
                config={'temperature': 1.0}
            )
            return response.text
        except Exception as e:
            if "rate_limit" in str(e).lower() or "RESOURCE_EXHAUSTED" in str(e):
                if attempt < max_retries:
                    wait = 20 * attempt
                    print(f"   Rate limited, waiting {wait}s...")
                    time.sleep(wait)
                else:
                    raise
            else:
                raise


def remove_ai_patterns(text):
    patterns = [
        (r'\bFurthermore\b', 'Also'),
        (r'\bMoreover\b', 'Also'),
        (r'\bHowever\b', 'But'),
        (r'\bTherefore\b', 'So'),
        (r'\bConsequently\b', 'So'),
        (r'\bNevertheless\b', 'But'),
        (r'\bAdditionally\b', 'Plus'),
        (r'\bThus\b', 'So'),
        (r'\bIn recent years\b', 'Lately'),
        (r'\bIt is important to note that\b', ''),
        (r'\bIt is worth noting that\b', ''),
        (r'\bresearch has shown that\b', 'studies show'),
        (r'\bstudies have demonstrated\b', 'research found'),
        (r'\bThe findings suggest that\b', 'Findings indicate'),
        (r'\bIn conclusion\b', 'Ultimately'),
        (r'\bIn summary\b', 'Overall'),
        (r'\bhas revolutionized\b', 'has changed'),
        (r'\bhas the potential to\b', 'can'),
        (r'\bplays a crucial role\b', 'matters'),
    ]
    for p, r in patterns:
        text = re.sub(p, r, text, flags=re.IGNORECASE)
    return re.sub(r'\s+', ' ', text).strip()


def inject_human_variation(text):
    if random.random() > 0.5 and len(text) > 200:
        phrase = random.choice(HUMAN_PHRASES)
        sentences = text.split('. ')
        if len(sentences) > 2:
            sentences.insert(len(sentences)//2, phrase)
            text = '. '.join(sentences)
    return text


def generate_paper_gemini(topic):
    print(f"\n=== ZERO PLAGIARISM: {topic} ===\n")
    
    sections = {}
    
    prompts = {
        "Abstract": f"""Write 150-word abstract about {topic}. 
Use I, we. Tell story why matters. End with finding. No citations.""",
        
        "Introduction": f"""Write 500-word intro about {topic}.
Start with problem. Use I, we constantly. Tell story. No "In recent years".""",
        
        "Literature Review": f"""Write 600-word lit review about {topic}.
Use "Some believe X, others argue Y". Use I think, my view. No bullets.""",
        
        "Methodology": f"""Write 400-word methodology about {topic}.
Explain approach, data, tools, challenges. Conversational, like friend.""",
        
        "Discussion": f"""Write 500-word discussion about {topic}.
Results meaning, surprises, limitations, your view. Honest, analytical.""",
        
        "Conclusion": f"""Write 250-word conclusion about {topic}.
Key takeaways, implications, future, question. No "In conclusion".""",
    }
    
    for name, prompt in prompts.items():
        print(f"Writing {name}...")
        content = generate_with_gemini(prompt)
        content = remove_ai_patterns(content)
        content = inject_human_variation(content)
        sections[name] = content
        print(f"   OK")
        time.sleep(1)
    
    # Combine
    full = f"# {topic}\n\n"
    for n, c in sections.items():
        full += f"## {n}\n\n{c}\n\n"
    
    # Save
    os.makedirs("outputs", exist_ok=True)
    safe = re.sub(r'[^\w\s]', '', topic)[:20].replace(' ', '_')
    filename = f"outputs/{safe}_gemini.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full)
    
    ai_count = len(re.findall(r'\b(However|Therefore|Furthermore)\b', full, re.I))
    print(f"\n=== DONE! Saved to {filename} ===")
    print(f"Formal transitions: {ai_count}")
    
    return full


if __name__ == "__main__":
    generate_paper_gemini("AI in Healthcare")