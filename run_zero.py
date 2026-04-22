"""
ZERO PLAGIARISM RESEARCH PAPER GENERATOR
=========================================
Fixed version with better error handling and rate limit management
"""

import os
import re
import time
import random
from dotenv import load_dotenv
from groq import Groq
from google import genai

load_dotenv()

HUMAN_PHRASES = [
    "Here's the thing...",
    "What surprised us was...",
    "We didn't expect that...",
    "On the flip side...",
    "It was interesting to note...",
    "One thing that stood out...",
    "Honestly, I think...",
    "This got me thinking...",
    "What really matters is...",
    "Let me explain...",
]

AI_PATTERNS_TO_REMOVE = [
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
    (r'\bCurrently\b', 'Now'),
    (r'\bIt is important to note that\b', ''),
    (r'\bIt is worth noting that\b', ''),
    (r'\bIt should be noted that\b', ''),
    (r'\bresearch has shown that\b', 'studies show'),
    (r'\bstudies have demonstrated\b', 'research found'),
    (r'\bThe findings suggest that\b', 'Findings indicate'),
    (r'\bIt can be concluded that\b', 'This shows'),
    (r'\bIn conclusion\b', 'Ultimately'),
    (r'\bTo conclude\b', 'Finally'),
    (r'\bIn summary\b', 'Overall'),
    (r'\bTo summarize\b', 'Basically'),
    (r'\bhas revolutionized\b', 'has changed'),
    (r'\bhas the potential to\b', 'can'),
    (r'\bplays a crucial role\b', 'matters'),
    (r'\bis becoming increasingly\b', 'is getting more'),
    (r'\bcannot be ignored\b', 'matters'),
    (r'\bplays a vital role\b', 'is important'),
    (r'\bit is worth mentioning\b', ''),
    (r'\bof paramount importance\b', 'is vital'),
]

def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")
    if api_key:
        return Groq(api_key=api_key)
    return None

def get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        return genai.Client(api_key=api_key)
    return None

def generate_with_groq(client, prompt, max_retries=3):
    for attempt in range(1, max_retries + 1):
        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=1.0,
            )
            return response.choices[0].message.content
        except Exception as e:
            error_str = str(e).lower()
            if "rate_limit" in error_str and attempt < max_retries:
                wait = 60 * attempt
                print(f"   Groq rate limited, waiting {wait}s...")
                time.sleep(wait)
            else:
                print(f"   Groq error: {str(e)[:80]}")
                return None
    return None

def generate_with_gemini(client, prompt, max_retries=3):
    for attempt in range(1, max_retries + 1):
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt,
                config={'temperature': 1.0}
            )
            return response.text
        except Exception as e:
            error_str = str(e)
            if "RESOURCE_EXHAUSTED" in error_str or "rate_limit" in error_str.lower():
                if attempt < max_retries:
                    wait = 30 * attempt
                    print(f"   Gemini rate limited, waiting {wait}s...")
                    time.sleep(wait)
                else:
                    print(f"   Gemini quota exhausted")
                    return None
            else:
                print(f"   Gemini error: {error_str[:80]}")
                return None
    return None

def remove_ai_patterns(text):
    for pattern, replacement in AI_PATTERNS_TO_REMOVE:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\.\s*\.', '.', text)
    text = re.sub(r',\s*,', ',', text)
    return text.strip()

def inject_human_variation(text):
    if random.random() > 0.3 and len(text) > 200:
        phrase = random.choice(HUMAN_PHRASES)
        sentences = text.split('. ')
        if len(sentences) > 2:
            pos = random.randint(1, len(sentences)-1)
            sentences.insert(pos, phrase)
            text = '. '.join(sentences)
    return text

def process_section(text):
    if not text:
        return text
    text = remove_ai_patterns(text)
    text = inject_human_variation(text)
    return text

def generate_section(client, client_type, section_name, topic):
    prompts = {
        "Abstract": f"""Write 150-word abstract about {topic}.
Use I, we. Tell story why this matters. End with key finding.
NO citations. Conversational academic style.""",
        
        "Introduction": f"""Write 500-word introduction about {topic}.
START with real problem. Use I, we constantly. Tell story.
NO "In recent years", NO "has revolutionized". Natural flow.""",
        
        "Literature Review": f"""Write 600-word lit review about {topic}.
Use: "Some believe X, others argue Y". Use "I think", "In my view".
Compare approaches, find gaps. NO bullets, NO lists.""",
        
        "Methodology": f"""Write 400-word methodology about {topic}.
Explain: approach and why, data collection, tools used, challenges faced.
CONVERSATIONAL, like explaining to friend. Not "The methodology consists of".""",
        
        "Discussion": f"""Write 500-word discussion about {topic}.
Include: what results mean, surprising findings, limitations, your interpretation.
Be honest, analytical. Use: we found, I think, surprisingly.""",
        
        "Conclusion": f"""Write 250-word conclusion about {topic}.
Key takeaways, implications, future research, end with question.
NO "In conclusion" or "To summarize"."""
    }
    
    prompt = f"""TOPIC: {topic}

Write the '{section_name}':
{prompts[section_name]}

Write like HUMAN researcher. Unique sentences. NEVER copy from any source."""
    
    if client_type == "groq":
        return generate_with_groq(client, prompt)
    else:
        return generate_with_gemini(client, prompt)

def generate_zero_plagiarism_paper(topic):
    print(f"\n{'='*50}")
    print(f"ZERO PLAGIARISM: {topic}")
    print(f"{'='*50}\n")
    
    groq_client = get_groq_client()
    gemini_client = get_gemini_client()
    
    client = groq_client or gemini_client
    client_type = "groq" if groq_client else "gemini"
    
    if not client:
        print("ERROR: No API key found in .env file!")
        return None
    
    print(f"Using: {client_type.upper()}\n")
    
    sections = {}
    
    section_order = ["Abstract", "Introduction", "Literature Review", 
                     "Methodology", "Discussion", "Conclusion"]
    
    for i, section_name in enumerate(section_order):
        print(f"Writing {section_name}...")
        
        content = generate_section(client, client_type, section_name, topic)
        
        if content:
            content = process_section(content)
            sections[section_name] = content
            print(f"   OK ({len(content.split())} words)")
        else:
            print(f"   FAILED - using fallback")
            sections[section_name] = f"[{section_name} content - please regenerate]"
        
        time.sleep(2)
    
    full_paper = f"# {topic}\n\n"
    for section_name in section_order:
        if section_name in sections:
            full_paper += f"## {section_name}\n\n{sections[section_name]}\n\n"
    
    os.makedirs("outputs", exist_ok=True)
    safe_topic = re.sub(r'[^\w\s]', '', topic)[:20].replace(' ', '_')
    filename = f"outputs/{safe_topic}_zero.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full_paper)
    
    ai_count = len(re.findall(r'\b(However|Therefore|Furthermore|Moreover|Consequently)\b', full_paper, re.I))
    
    print(f"\n{'='*50}")
    print(f"PAPER GENERATED!")
    print(f"Saved to: {filename}")
    print(f"Formal transitions: {ai_count}")
    print(f"{'='*50}")
    
    return full_paper

if __name__ == "__main__":
    topic = "AI in Healthcare"
    generate_zero_plagiarism_paper(topic)