"""
Planner Agent — Creates detailed, structured research paper outlines.
Uses carefully engineered prompts for high-quality academic planning.
"""
import os
import sys
import time
import logging
from utils.gemini_helper import call_gemini
from config import TEMPERATURE_PLANNING

logger = logging.getLogger(__name__)

def create_outline(topic: str) -> str:
    """
    Generate a comprehensive academic paper outline for the given topic.
    Returns structured outline text.
    """
    prompt = f"""You are an expert academic research planner with 15 years of experience 
structuring papers for top-tier journals (IEEE, ACM, Nature, Springer).

Create a comprehensive, publication-ready outline for a research paper on:
**"{topic}"**

Your outline MUST include these sections with detailed guidance:

1. **Abstract** (150-200 words)
   - Research problem statement
   - Methodology overview
   - Key findings summary
   - Significance of work

2. **Introduction** (500-600 words)
   - Background and motivation
   - Problem statement with real-world impact
   - Research objectives (at least 3)
   - Paper organization overview

3. **Literature Review** (700-800 words)
   - Identify 4-5 key research themes
   - For each theme: existing work, gaps, and limitations
   - Comparative analysis of approaches
   - Research gap this paper addresses

4. **Methodology** (500-600 words)
   - System architecture / framework
   - Algorithms or approaches used
   - Data sources and preprocessing
   - Evaluation metrics

5. **Results and Discussion** (600-700 words)
   - Key findings with specific data points
   - Comparison with existing methods
   - Analysis of strengths and limitations
   - Statistical significance discussion

6. **Conclusion** (300-400 words)
   - Summary of contributions
   - Key takeaways
   - Practical implications

7. **Future Scope** (200-300 words)
   - 3-5 concrete future research directions
   - Potential improvements

For each section provide:
- 4-6 detailed bullet points describing what to write
- Key concepts, theories, and technologies to reference
- Suggested statistics or data points to include
- Maintain formal academic tone throughout"""

    logger.info(f"Creating outline for: {topic}")
    return call_gemini(prompt, temperature=TEMPERATURE_PLANNING)

if __name__ == "__main__":
    topic = "Impact of AI on Indian Healthcare"
    for attempt in range(3):
        try:
            outline = create_outline(topic)
            print("\n=== GENERATED OUTLINE ===\n")
            sys.stdout.write(outline)
            sys.stdout.flush()
            break
        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")
            if attempt < 2:
                time.sleep(5)
            else:
                raise