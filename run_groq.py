import os
import sys
from dotenv import load_dotenv
from groq import Groq
from tools.arxiv_tool import search_arxiv
from tools.vector_db import VectorDB
from agents.citation_agent import format_ieee_citation

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_with_groq(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content

def generate_paper(topic, num_papers=10):
    print(f"\nGenerating paper on: {topic}")
    
    print("Step 1: Researching papers...")
    papers = search_arxiv(topic, num_papers)
    print(f"   Found {len(papers)} papers")
    
    print("Step 2: Writing ORIGINAL content...")
    
    sections = {}
    section_list = [
        ("Abstract", "Write 150 words. Summarize the key problem, your approach, and main findings in YOUR OWN WORDS."),
        ("Introduction", "Explain WHY this topic matters. Give context. State the research gap. Do NOT copy from papers."),
        ("Literature Review", "Compare different approaches. Add YOUR analysis of what works and what doesn't."),
        ("Methodology", "Describe how YOU would approach solving this problem."),
        ("Discussion", "Give YOUR interpretation of implications."),
        ("Conclusion", "Summarize YOUR key takeaways.")
    ]
    
    for section_name, instructions in section_list:
        print(f"   Writing {section_name}...")
        
        paper_summaries = "\n".join([f"- {p['title']}: {p['summary'][:200]}..." for p in papers[:5]])
        
        prompt = f"""You are an expert researcher writing an ORIGINAL research paper on: {topic}

RESEARCH (use for inspiration - do NOT copy):
{paper_summaries}

WRITE THE '{section_name}' SECTION:
{instructions}

IMPORTANT:
- NEVER copy text from papers
- Use YOUR OWN WORDS
- Add YOUR OWN analysis
- Cite sources like [Author, Year]
- Make it 100% original"""

        sections[section_name] = generate_with_groq(prompt)
    
    print("Step 3: Adding references...")
    references = format_ieee_citation(papers)
    
    full_paper = f"# {topic}\n\n"
    for section, content in sections.items():
        full_paper += f"\n## {section}\n\n{content}\n"
    full_paper += f"\n## References\n\n{references}\n\n---\nGenerated with AI assistance."
    
    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/{topic[:30].replace(' ', '_')}_original.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full_paper)
    
    print(f"\nPaper saved to {filename}")
    return full_paper

if __name__ == "__main__":
    topic = "AI in Healthcare"
    paper = generate_paper(topic)
    print("\n" + "="*50)
    print("PAPER GENERATED SUCCESSFULLY!")
    print("="*50)