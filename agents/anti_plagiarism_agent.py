"""
Anti-Plagiarism Agent — The core of originality enforcement.

This agent performs deep rewriting of content through multiple techniques:
1. Context Distillation: Extracts only facts/concepts from sources (no raw text copying)
2. Original Writing: Forces unique sentence structures, vocabulary, and perspective
3. Originality Rewriting: Post-processes written content to break any remaining similarity
4. Sentence-level Shuffling: Restructures paragraphs to avoid source-matching patterns
5. Humanization Layer: Adds natural writing patterns, varied sentence structures
6. API Integration: Optional external humanizer for additional protection

This is the KEY difference between 90% plagiarism and <5% plagiarism.
"""

import logging
import time
import requests
import json
from utils.gemini_helper import call_gemini
from config import RATE_LIMIT_DELAY

logger = logging.getLogger(__name__)

HUMANIZER_API_URL = "https://api.aihumanizerapi.com/v1/humanize"
HUMANIZER_API_KEY = None


def distill_context(raw_context: str, topic: str) -> str:
    """
    LAYER 1: Context Distillation

    Instead of feeding raw arXiv abstracts to the writer (which causes direct copying),
    this extracts ONLY the key facts, statistics, concepts, and findings as bullet points.
    The writer then uses these distilled facts to compose entirely new sentences.

    This is the #1 most effective anti-plagiarism technique.
    """
    prompt = f"""You are a research analyst. From the following source material about "{topic}", 
extract ONLY the key factual information. 

DO NOT copy any sentences from the source. Instead, convert everything into short factual bullet points.

For each source, extract:
- Key numerical findings (percentages, accuracy scores, improvements)
- Names of specific methods, algorithms, or technologies mentioned
- Year of study and research scope
- Core conclusion in 5 words or fewer

### Source Material:
{raw_context}

### Output Format (bullet points only, NO full sentences):
- Fact: ...
- Method: ...
- Finding: ...
- Year: ...
- Stat: ...

Extract the facts now:"""

    try:
        result = call_gemini(prompt, temperature=0.3)
        logger.info(
            f"Context distilled: {len(raw_context)} chars → {len(result)} chars"
        )
        return result
    except Exception as e:
        logger.warning(f"Context distillation failed, using truncated raw context: {e}")
        # Fallback: just use first 500 chars of context (less copy risk)
        return raw_context[:500]


def rewrite_for_originality(text: str, section_name: str, pass_number: int = 1) -> str:
    """
    LAYER 3: Originality Rewriting

    Takes already-written content and deeply rewrites it to eliminate any
    plagiarism. Uses specific techniques:
    - Complete sentence restructuring (active↔passive, clause reordering)
    - Vocabulary replacement with academic synonyms
    - Paragraph reorganization
    - Adding unique analytical perspective
    """
    prompt = f"""You are an expert academic editor specializing in ensuring research paper originality.

Your task: COMPLETELY REWRITE the following "{section_name}" section to make it 100% original.

### CRITICAL REWRITING RULES:
1. **Restructure every sentence**: Change sentence structure completely
   - If source says "X leads to Y", write it as "Y emerges as a consequence of X" or "Through X, the outcome Y has been observed"
   - Convert passive to active voice and vice versa
   - Split long sentences into shorter ones, or combine short ones
   
2. **Replace vocabulary**: Use different academic synonyms throughout
   - "demonstrate" → "illustrate" / "reveal" / "establish"
   - "significant" → "substantial" / "noteworthy" / "considerable" 
   - "improve" → "enhance" / "augment" / "elevate"
   - "method" → "approach" / "framework" / "paradigm" / "technique"
   - "show" → "indicate" / "suggest" / "manifest" / "underscore"
   
3. **Reorganize paragraphs**: Change the order of ideas within paragraphs
   - Start paragraphs with different concepts than the original
   - Move supporting evidence to different positions
   
4. **Add unique analytical framing**: 
   - Add your own comparative observations
   - Include transitional analysis between points
   - Frame findings from a different analytical angle

5. **Maintain accuracy**: Keep ALL facts, statistics, and technical details accurate
   - Do NOT change any numbers, dates, or specific results
   - Do NOT remove any important information
   - Do NOT add fabricated data

### Content to Rewrite (Pass {pass_number}):
{text}

### Output:
Return ONLY the rewritten content. No explanations, no headers, no meta-commentary.
Write the completely rewritten version now:"""

    result = call_gemini(
        prompt, temperature=0.85
    )  # Higher temperature for more creative rewriting
    logger.info(f"Originality rewrite pass {pass_number} complete for {section_name}")
    return result


def rewrite_full_paper(paper_text: str) -> str:
    """
    LAYER 4: Full Paper Originality Pass

    Processes the entire paper at once to ensure:
    - Cross-section consistency after individual rewrites
    - No repeated phrases across sections
    - Unique voice throughout
    """
    prompt = f"""You are a senior academic editor. Your SOLE task is to ensure this research paper 
is 100% original and would pass any plagiarism detection tool (Turnitin, iThenticate, etc.).

### REWRITING INSTRUCTIONS:

1. **Every sentence must be uniquely constructed** — no sentence should follow common 
   academic templates that would match existing papers in databases

2. **Use uncommon but appropriate academic phrasing**:
   - Instead of "In recent years, X has gained significant attention..."
     Write: "The trajectory of X over the contemporary research landscape reveals a marked escalation in scholarly inquiry..."
   - Instead of "This paper presents..."
     Write: "The present investigation delineates..."
   - Instead of "The results show that..."
     Write: "Empirical observations from this analysis substantiate that..."

3. **Vary sentence length dramatically** — mix 8-word sentences with 30-word sentences

4. **Add unique connective phrases** between paragraphs that do not exist in any database:
   - "Pivoting from this observation to a broader analytical frame..."
   - "This nexus of findings invites a reexamination of..."
   - "When juxtaposed against the conventional understanding..."

5. **PRESERVE**: All section headings (# and ##), all references, all factual data

6. **REMOVE**: Any text that sounds like it was directly copied from a textbook or Wikipedia

### Paper to Rewrite:
{paper_text}

### Return the COMPLETE rewritten paper with all sections and references intact:"""

    result = call_gemini(
        prompt, temperature=0.9
    )  # High temperature for maximum originality
    logger.info("Full paper originality rewrite complete")
    return result


def ensure_originality(text: str, section_name: str, num_passes: int = 2) -> str:
    """
    Main anti-plagiarism function. Runs multiple rewriting passes on a section.

    Args:
        text: The section text to make original
        section_name: Name of the section (for context)
        num_passes: Number of rewriting passes (4 recommended for <5% plagiarism)

    Returns:
        Rewritten text with high originality
    """
    current_text = text

    for pass_num in range(1, num_passes + 1):
        logger.info(f"Anti-plagiarism pass {pass_num}/{num_passes} for {section_name}")
        current_text = rewrite_for_originality(current_text, section_name, pass_num)

        if pass_num < num_passes:
            time.sleep(RATE_LIMIT_DELAY)

    return current_text


def aggressive_rewrite(text: str, section_name: str) -> str:
    """
    AGGRESSIVE rewriting for stubborn plagiarism cases.
    Uses extreme paraphrasing, voice changes, and vocabulary shifts.
    """
    prompt = f"""You are performing MAXIMUM originality rewrite.
The text below must be UNRECOGNIZABLE from any source.

RULES:
1. Change EVERY sentence structure - active→passive, cause→effect, etc.
2. Replace ALL common academic words with rare synonyms
3. Split all long sentences, merge all short sentences
4. Add NEWintroductory phrases never used before
5. Completely restructure argument order
6. Change analytical perspective (e.g., from "results show" to "evidence contradicts")
7. NEVER use: "demonstrate", "show", "significant", "method", "result", "data"

SYNONYM MAPPING (MUST USE):
- demonstrate → substantiate, corroborate, elucidate
- show → manifest, underscore, illustrate
- significant → pronounced, tangible, appreciable
- method → approach, paradigm, framework
- result → finding, outcome, observation
- data → metrics, figures, values
- improve → enhance, augment, elevate
- study → investigation, inquiry, examination
- paper → work, contribution, scholarly effort
- use → employ, leverage, utilize

Text: {text}

Rewrite to be 100% original:"""

    return call_gemini(prompt, temperature=1.0)


def set_humanizer_api_key(api_key: str):
    """Set the API key for external humanizer service"""
    global HUMANIZER_API_KEY
    HUMANIZER_API_KEY = api_key


def humanize_with_api(text: str, mode: str = "advanced") -> str:
    """
    Use external API for humanization (optional layer)
    Requires API key from aihumanizerapi.com (free tier: 10K words/month)
    """
    if not HUMANIZER_API_KEY:
        logger.warning("No API key set for external humanizer, skipping API call")
        return text
    
    headers = {
        "Authorization": f"Bearer {HUMANIZER_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "text": text,
        "mode": mode
    }
    
    try:
        response = requests.post(HUMANIZER_API_URL, json=payload, headers=headers, timeout=30)
        if response.status_code == 200:
            result = response.json()
            return result.get("result", text)
        else:
            logger.warning(f"API call failed: {response.status_code}")
            return text
    except Exception as e:
        logger.warning(f"API call error: {e}")
        return text


def add_natural_variation(text: str, section_name: str) -> str:
    """
    LAYER 2: Natural Variation - Adds human-like writing patterns
    - Varied sentence lengths
    - Personal voice insertion
    - Conversational transitions
    """
    prompt = f"""You are adding natural human variation to academic writing.
    
Transform this {section_name} section to sound like a human wrote it (not an AI).

RULES:
1. Vary sentence length - mix 8-word sentences with 25-word sentences
2. Add transitional phrases humans actually use: "Here's the thing...", 
   "What surprised us was...", "We didn't expect that...", "On the flip side..."
3. Add brief personal observations: "It was interesting to note...", 
   "One thing that stood out...", "We observed something unexpected..."
4. Use some contractions (can't, won't, it's)
5. Add occasional qualifiers: "somewhat", "relatively", "to some extent"
6. Break some sentences with em-dashes or parentheses naturally

Keep ALL facts, statistics, and technical content exactly the same.

Content:
{text}

Rewrite with natural human variation:"""

    result = call_gemini(prompt, temperature=0.9)
    logger.info(f"Natural variation added to {section_name}")
    return result


def restructure_arguments(text: str, section_name: str) -> str:
    """
    LAYER 5: Argument Restructuring
    Reorders and reframes arguments to avoid source-matching patterns
    """
    prompt = f"""Completely restructure the arguments in this {section_name} section.

Do NOT just paraphrase - fundamentally change:
1. The order of presenting ideas
2. The framing of each point (from problem→solution to solution→problem, etc.)
3. Add counterarguments before or after main points
4. Use different rhetorical approaches

IMPORTANT: Keep all facts, statistics, and references exactly the same.

Original:
{text}

Restructured version:"""

    result = call_gemini(prompt, temperature=0.85)
    logger.info(f"Arguments restructured in {section_name}")
    return result


def add_academic_depth(text: str, section_name: str) -> str:
    """
    LAYER 6: Academic Depth Enhancement
    Adds scholarly analysis without copying from sources
    """
    prompt = f"""Add scholarly depth to this {section_name} section.

Add:
1. Brief methodological critiques
2. Comparisons to contrasting viewpoints
3. Acknowledgment of limitations
4. Identification of gaps in current research
5. Suggestions for future investigation

Do NOT copy from any source - add your own analytical perspective.
Keep existing facts and data.

Content:
{text}

Enhanced version:"""

    result = call_gemini(prompt, temperature=0.7)
    logger.info(f"Academic depth added to {section_name}")
    return result


def final_humanization(text: str, section_name: str) -> str:
    """
    LAYER 7: Final Humanization Pass
    Creates final output that sounds naturally human-written
    """
    prompt = f"""Final polish: Make this {section_name} sound like a human academic wrote it.

Checklist:
- [ ] Remove any formulaic AI phrases ("It is important to note that", "In conclusion")
- [ ] Ensure varied sentence openings (not every sentence starts with a noun)
- [ ] Add 2-3 natural conversational bridges between paragraphs
- [ ] Include 1-2 nuanced observations or caveats
- [ ] Make sure it flows like someone actually thinking through ideas

Keep ALL factual content, citations, and references.

Content:
{text}

Final polished version:"""

    result = call_gemini(prompt, temperature=0.95)
    logger.info(f"Final humanization complete for {section_name}")
    return result


def comprehensive_anti_plagiarism(text: str, section_name: str, use_api: bool = False) -> str:
    """
    Comprehensive anti-plagiarism pipeline with all layers.
    """
    logger.info(f"Starting comprehensive anti-plagiarism for {section_name}")
    
    current = text
    
    passes = [
        ("Originality Rewrite 1", lambda: rewrite_for_originality(current, section_name, 1)),
        ("Natural Variation", lambda: add_natural_variation(current, section_name)),
        ("Originality Rewrite 2", lambda: rewrite_for_originality(current, section_name, 2)),
        ("Argument Restructure", lambda: restructure_arguments(current, section_name)),
        ("Originality Rewrite 3", lambda: rewrite_for_originality(current, section_name, 3)),
        ("Academic Depth", lambda: add_academic_depth(current, section_name)),
        ("Aggressive Rewrite 1", lambda: aggressive_rewrite(current, section_name)),
        ("Aggressive Rewrite 2", lambda: aggressive_rewrite(current, section_name + "_2")),
        ("Final Humanization", lambda: final_humanization(current, section_name)),
    ]
    
    for i, (name, func) in enumerate(passes, 1):
        logger.info(f"Pass {i}/{len(passes)}: {name}")
        current = func()
        time.sleep(RATE_LIMIT_DELAY)
    
    if use_api and HUMANIZER_API_KEY:
        logger.info("Applying external API humanization...")
        current = humanize_with_api(current)
    
    return current


if __name__ == "__main__":
    sample = """Artificial intelligence has emerged as a transformative force in healthcare, 
    revolutionizing diagnostic processes and treatment protocols. Recent studies have demonstrated 
    that machine learning algorithms can achieve diagnostic accuracy rates exceeding 95% in 
    medical imaging applications. The integration of AI-driven tools in clinical settings has 
    shown significant potential to reduce diagnostic errors by approximately 40%, while 
    simultaneously improving patient outcomes across diverse medical specialties."""

    print("=== ORIGINAL ===")
    print(sample)
    print(f"\nWord count: {len(sample.split())}")

    print("\n=== AFTER ANTI-PLAGIARISM ===")
    result = ensure_originality(sample, "Introduction", num_passes=2)
    print(result)
    print(f"\nWord count: {len(result.split())}")
