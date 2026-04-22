import streamlit as st
import os
import re
import time
import random
from dotenv import load_dotenv
from groq import Groq
from tools.arxiv_tool import search_arxiv
from agents.citation_agent import format_ieee_citation
from tools.pdf_generator import create_pdf
from tools.local_plagiarism_checker import check_plagiarism, fix_patterns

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
]

def get_client():
    api_key = os.getenv("GROQ_API_KEY") or os.getenv("GEMINI_API_KEY")
    if os.getenv("GROQ_API_KEY"):
        return "groq", Groq(api_key=api_key)
    return "gemini", None

def generate_with_groq(client, prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=1.0
        )
        return response.choices[0].message.content
    except Exception as e:
        st.error(f"API Error: {str(e)[:100]}")
        return None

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
        (r'\bIt is\b', "It's"),
        (r'\bThis paper examines\b', 'This study explores'),
        (r'\bThe results indicate\b', 'Results show'),
    ]
    for p, r in patterns:
        text = re.sub(p, r, text, flags=re.IGNORECASE)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def inject_human_variation(text):
    if random.random() > 0.4 and len(text) > 150:
        phrase = random.choice(HUMAN_PHRASES)
        sentences = text.split('. ')
        if len(sentences) > 2:
            pos = random.randint(1, len(sentences)-1)
            sentences.insert(pos, phrase)
            text = '. '.join(sentences)
    return text

def process_section(text):
    text, _ = fix_patterns(text)
    text = remove_ai_patterns(text)
    text = inject_human_variation(text)
    return text

st.set_page_config(page_title="AI Research Paper Generator", page_icon="paper")

st.title("AI Research Paper Generator")
st.markdown("Generate research papers with **ZERO plagiarism** protection")

topic = st.text_input("Enter Research Topic", placeholder="e.g., AI in Healthcare")
num_papers = st.slider("Number of research papers for references", 3, 15, 5)

if st.button("Generate Paper", type="primary"):
    if topic:
        with st.spinner("Researching & Writing with anti-plagiarism..."):
            client_type, client = get_client()
            
            if not client:
                st.error("No API key found. Check .env file.")
                st.stop()
            
            try:
                papers = search_arxiv(topic, num_papers)
            except:
                papers = []
            
            prompts = {
                "Abstract": f"""Write 150-word abstract about {topic}.
Use I, we. Tell story why this matters. End with key finding. No citations needed.
Write in conversational academic style.""",
                
                "Introduction": f"""Write 500-word introduction about {topic}.
Start with real problem. Use I, we constantly. Tell story naturally.
NO "In recent years" or "has revolutionized". Natural flow.""",
                
                "Literature Review": f"""Write 600-word lit review about {topic}.
Use: "Some believe X, others argue Y". Use "I think", "In my view".
Compare approaches, find gaps. NO bullets, NO lists.""",
                
                "Methodology": f"""Write 400-word methodology about {topic}.
Explain: approach and why, data collection, tools used, challenges faced.
CONVERSATIONAL, like explaining to a friend. Not "The methodology consists of".""",
                
                "Discussion": f"""Write 500-word discussion about {topic}.
Include: what results mean, surprising findings, limitations, your interpretation.
Be honest and analytical. Use: we found, I think, surprisingly.""",
                
                "Conclusion": f"""Write 250-word conclusion about {topic}.
Key takeaways, implications for field, future research, end with question.
NO "In conclusion" or "To summarize"."""
            }
            
            sections = {}
            progress_bar = st.progress(0)
            
            for i, (section_name, instructions) in enumerate(prompts.items()):
                prompt = f"""TOPIC: {topic}

Write the '{section_name}':
{instructions}

Write like HUMAN researcher. Unique sentences. NEVER copy from any source."""
                
                with st.spinner(f"Writing {section_name}..."):
                    content = generate_with_groq(client, prompt)
                    if content:
                        content = process_section(content)
                        sections[section_name] = content
                    progress_bar.progress((i + 1) / len(prompts))
                    time.sleep(1)
            
            if papers:
                references = format_ieee_citation(papers)
            else:
                references = "[1] Author, \"Title of Paper,\" Year."
            
            full_paper = f"# {topic}\n\n"
            for section, content in sections.items():
                full_paper += f"## {section}\n\n{content}\n\n"
            full_paper += f"## References\n\n{references}"
            
            result = check_plagiarism(full_paper)
            
            st.success(f"Paper generated! Plagiarism score: {result['score']}")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("AI Patterns", result['ai_count'])
            with col2:
                st.metric("Human Patterns", result['human_count'])
            with col3:
                st.metric("Risk Level", result['score'])
            
            st.subheader("Paper Preview")
            st.text_area("", full_paper, height=250)
            
            os.makedirs("outputs", exist_ok=True)
            safe_topic = re.sub(r'[^\w\s]', '', topic)[:20].replace(' ', '_')
            
            md_filename = f"outputs/{safe_topic}.md"
            with open(md_filename, "w", encoding="utf-8") as f:
                f.write(full_paper)
            
            pdf_filename = f"outputs/{safe_topic}.pdf"
            create_pdf(full_paper, pdf_filename)
            
            with open(pdf_filename, "rb") as f:
                pdf_data = f.read()
            
            col1, col2 = st.columns(2)
            with col1:
                st.download_button(
                    label="Download Markdown",
                    data=full_paper,
                    file_name=f"{safe_topic}.md",
                    mime="text/markdown"
                )
            with col2:
                st.download_button(
                    label="Download PDF",
                    data=pdf_data,
                    file_name=f"{safe_topic}.pdf",
                    mime="application/pdf"
                )
    else:
        st.warning("Please enter a topic!")