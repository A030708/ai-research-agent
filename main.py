"""
ZERO PLAGIARISM RESEARCH PAPER GENERATOR
=========================================
Key features:
- Generates WITHOUT source context (can't copy what it doesn't see)
- Multiple anti-plagiarism passes
- Local pattern removal
- Human variation injection
"""

import os
import re
import time
from dotenv import load_dotenv
from groq import Groq
from google import genai
from tools.zero_plagiarism import apply_zero_plagiarism, check_plagiarism_local

load_dotenv()

def get_client():
    """Try Groq first, then Gemini"""
    groq_key = os.getenv("GROQ_API_KEY")
    if groq_key:
        return "groq", Groq(api_key=groq_key)
    
    gemini_key = os.getenv("GEMINI_API_KEY")
    if gemini_key:
        return "gemini", genai.Client(api_key=gemini_key)
    
    return None, None

def generate_with_groq(client, prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=1.0,
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Groq error: {str(e)[:60]}")
        return None

def generate_with_gemini(client, prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt,
            config={'temperature': 1.0}
        )
        return response.text
    except Exception as e:
        print(f"Gemini error: {str(e)[:60]}")
        return None

def generate_paper(topic):
    print(f"\n{'='*50}")
    print(f"ZERO PLAGIARISM: {topic}")
    print(f"{'='*50}\n")
    
    client_type, client = get_client()
    
    if not client:
        print("ERROR: No API key found!")
        print("Please add GROQ_API_KEY or GEMINI_API_KEY to .env")
        return None
    
    print(f"Using: {client_type.upper()}\n")
    
    sections = {}
    
    prompts = {
        "Abstract": f"""Write 150-word abstract for a research paper about {topic}.

RULES:
- Write from YOUR knowledge, not from any source
- Use first person: I, we, our
- Tell a brief story about WHY this topic matters
- End with one key finding or implication
- NO citations needed
- Natural, conversational academic style

Write now:""",

        "Introduction": f"""Write 500-word introduction for research paper on {topic}.

START WITH: a real problem or question
EXPLAIN: why this problem matters
DISCUSS: what others have tried
END WITH: what YOUR paper adds

RULES:
- Use I, we, our constantly
- Explain like telling a story
- NO "In recent years" or "has revolutionized"
- Natural paragraphs, good flow

Write:""",

        "Literature Review": f"""Write 600-word literature review for {topic}.

STYLE:
- Discuss different viewpoints and approaches
- "Some researchers believe X, others argue Y"
- Share YOUR analysis: "I think", "In my view"
- Compare and contrast approaches
- Identify gaps in current research

RULES:
- NO bullet points or lists
- Write in paragraphs
- Your opinion matters here

Write:""",

        "Methodology": f"""Write 400-word methodology for {topic}.

EXPLAIN:
- What approach did you use and why
- How did you collect/manage data
- What tools or techniques
- Challenges you faced
- What you'd do differently

STYLE: conversational, explain to friend
NO: "The methodology consists of..."

Write:""",

        "Discussion": f"""Write 500-word discussion for {topic}.

INCLUDE:
- What your results mean
- Surprising findings
- Limitations and challenges
- How it compares to other work
- Your interpretation

STYLE: honest, analytical
Use: we found, I think, surprisingly

Write:""",

        "Conclusion": f"""Write 250-word conclusion for {topic}.

INCLUDE:
- Key takeaways (1-2 sentences)
- What this means for the field
- Future research directions
- End with thought-provoking question

STYLE: memorable, brief
NO: "In conclusion"

Write:"""
    }
    
    for name, prompt in prompts.items():
        print(f"Writing {name}...")
        
        if client_type == "groq":
            content = generate_with_groq(client, prompt)
        else:
            content = generate_with_gemini(client, prompt)
        
        if content:
            # Apply zero plagiarism fixes
            content = apply_zero_plagiarism(content)
            sections[name] = content
            print(f"   OK ({len(content.split())} words)")
        else:
            print(f"   FAILED")
            sections[name] = f"[{name} content - generation failed]"
        
        time.sleep(1.5)
    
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
    
    # Check
    check = check_plagiarism_local(full_paper)
    
    print(f"\n{'='*50}")
    print(f"PAPER GENERATED!")
    print(f"Saved to: {filename}")
    print(f"Plagiarism level: {check['score']} ({check['count']} patterns)")
    print(f"{'='*50}")
    
    return full_paper

if __name__ == "__main__":
    topic = "AI in Healthcare"
    generate_paper(topic)