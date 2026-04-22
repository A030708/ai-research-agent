import os
import sys
from tools.arxiv_tool import search_arxiv
from tools.vector_db import VectorDB
from agents.citation_agent import format_ieee_citation

def generate_with_ollama(prompt):
    try:
        from ollama import chat
        response = chat('llama3.2', messages=[{'role': 'user', 'content': prompt}])
        return response['message']['content']
    except Exception as e:
        print(f"Ollama error: {e}")
        return None

def generate_paper(topic, num_papers=10):
    print(f"\nGenerating paper on: {topic}")

    print("Step 1: Researching papers...")
    papers = search_arxiv(topic, num_papers)
    print(f"   Found {len(papers)} papers")

    print("Step 2: Storing in vector DB...")
    db = VectorDB()
    db.add_papers(papers)

    print("Step 3: Writing sections...")
    sections = {}
    section_list = ["Abstract", "Introduction", "Literature Review",
                    "Methodology", "Discussion", "Conclusion"]

    for section in section_list:
        print(f"   Writing {section}...")
        context = db.search(section, 3)
        context_text = str(context['documents'])

        prompt = f"""Write the '{section}' section for a research paper on: {topic}

Use this research context:
{context_text}

Requirements:
- Academic, formal tone
- Include specific facts
- Use proper paragraph structure"""

        content = generate_with_ollama(prompt)
        if content:
            sections[section] = content
        else:
            sections[section] = f"[{section} content - using Ollama]"

    print("Step 4: Adding citations...")
    references = format_ieee_citation(papers)

    full_paper = f"# {topic}\n\n"
    for section, content in sections.items():
        full_paper += f"\n## {section}\n\n{content}\n"
    full_paper += f"\n## References\n\n{references}"

    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/{topic[:30].replace(' ', '_')}_ollama.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(full_paper)

    print(f"\nPaper saved to {filename}")
    return full_paper

if __name__ == "__main__":
    topic = "AI in Healthcare"
    paper = generate_paper(topic)
    print("\n" + "="*50)
    print("PAPER GENERATED SUCCESSFULLY WITH OLLAMA!")
    print("="*50)