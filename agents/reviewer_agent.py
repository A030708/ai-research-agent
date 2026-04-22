"""
Reviewer Agent — Reviews and improves research paper quality.
Performs grammar, coherence, and academic tone checks.
"""
import os
import logging
from utils.gemini_helper import call_gemini
from config import TEMPERATURE_REVIEWING

logger = logging.getLogger(__name__)

def review_paper(paper_text: str) -> str:
    """
    Review and improve a complete research paper.
    Fixes grammar, improves flow, ensures academic tone, and strengthens coherence.
    
    Args:
        paper_text: The full paper text to review
    
    Returns:
        Improved version of the paper
    """
    prompt = f"""You are a senior peer reviewer for top-tier academic journals (IEEE, Nature, ACM).
You have reviewed over 500 papers and know exactly what makes a paper publishable.

Review and IMPROVE this research paper. Make the following enhancements:

1. **Grammar & Language**: Fix any grammatical errors, awkward phrasing, or informal language
2. **Academic Tone**: Ensure consistent formal academic tone throughout
3. **Coherence & Flow**: Improve transitions between paragraphs and sections
4. **Clarity**: Make complex ideas clearer without oversimplifying
5. **Redundancy**: Remove repetitive content across sections
6. **Consistency**: Ensure consistent terminology and writing style
7. **Strength**: Strengthen weak arguments with better phrasing

### Rules:
- Keep ALL section headings exactly as they are (# and ## format)
- Keep ALL references/citations exactly as they are
- Do NOT add new content or fabricate statistics
- Do NOT remove any sections
- Return the COMPLETE improved paper, not just suggestions
- Maintain the same overall structure

### Paper to Review:
{paper_text}

Return the complete improved paper:"""

    logger.info("Reviewing paper for quality improvements...")
    return call_gemini(prompt, temperature=TEMPERATURE_REVIEWING)

def review_section(section_name: str, section_text: str) -> str:
    """
    Review and improve a single section (lighter-weight than full paper review).
    """
    prompt = f"""You are a peer reviewer. Improve this '{section_name}' section:
- Fix grammar and spelling
- Ensure formal academic tone
- Improve paragraph transitions
- Make arguments stronger

Return ONLY the improved section text, nothing else.

Section:
{section_text}"""

    return call_gemini(prompt, temperature=TEMPERATURE_REVIEWING)

if __name__ == "__main__":
    sample = """## Introduction

AI is really changing healthcare alot. Many studies show that machine learning 
can help doctors make better decisions. This paper talks about how AI is being 
used in hospitals and clinics around the world. We will look at different ways 
AI is helping and what problems still exist."""
    
    improved = review_section("Introduction", sample)
    print("=== IMPROVED ===")
    print(improved)