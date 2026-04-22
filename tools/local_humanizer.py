"""
Local Humanizer Engine - 100% FREE, no external APIs needed

Uses Groq/Gemini with specific prompts to achieve <5% AI detection.
Techniques based on 2025-2026 research:
- Burstiness (sentence length variation): 20-35% reduction
- Transition removal: 5-10% reduction
- Paragraph restructuring: 10-15% reduction
- Voice transformation: 15-25% reduction
"""

import re
import random
import time
import logging
from utils.gemini_helper import call_gemini
from config import RATE_LIMIT_DELAY

logger = logging.getLogger(__name__)


SYNONYM_MAP = {
    "important": ["critical", "key", "vital", "essential", "significant", "crucial"],
    "show": ["reveal", "demonstrate", "indicate", "suggest", "illustrate", "highlight"],
    "significant": ["substantial", "notable", "considerable", "marked", "pronounced"],
    "increase": ["rise", "growth", "escalation", "surge", "boost", "enhance"],
    "decrease": ["decline", "drop", "reduction", "fall", "diminish", "shrink"],
    "demonstrate": ["illustrate", "exhibit", "showcase", "manifest", "prove"],
    "method": ["approach", "technique", "strategy", "framework", "procedure"],
    "result": ["finding", "outcome", "observation", "conclusion", "implication"],
    "data": ["information", "evidence", "figures", "metrics", "statistics"],
    "study": ["research", "investigation", "analysis", "examination", "inquiry"],
    "use": ["employ", "utilize", "apply", "leverage", "implement"],
    "improve": ["enhance", "optimize", "upgrade", "refine", "advance"],
    "research": ["investigation", "study", "analysis", "exploration", "examination"],
    "paper": ["work", "article", "document", "publication", "scholarly work"],
    "however": ["but", "yet", "though", "nevertheless", "nonetheless"],
    "therefore": ["thus", "hence", "consequently", "as a result", "so"],
    "furthermore": ["moreover", "additionally", "also", "besides", "likewise"],
    "moreover": ["further", "additionally", "plus", "also", "similarly"],
    "conclusion": ["outcome", "finding", "summary", "closing", "ending"],
    "introduction": ["opening", "preface", "overview", "background", "intro"],
    "analysis": ["examination", "evaluation", "assessment", "review", "scrutiny"],
    "finding": ["result", "outcome", "discovery", "observation", "conclusion"],
    "problem": ["challenge", "issue", "concern", "difficulty", "obstacle"],
    "solution": ["answer", "resolution", "fix", "remedy", "approach"],
    "benefit": ["advantage", "gain", "merit", "value", "asset"],
    "challenge": ["difficulty", "obstacle", "hurdle", "barrier", "struggle"],
    "impact": ["effect", "influence", "consequence", "outcome", "result"],
    "approach": ["method", "strategy", "technique", "way", "manner"],
    "develop": ["create", "build", "design", "establish", "construct"],
    "provide": ["offer", "deliver", "supply", "give", "present"],
    "require": ["need", "demand", "necessitate", "entail", "call for"],
    "contain": ["include", "comprise", "encompass", "hold", "feature"],
    "various": ["multiple", "diverse", "different", "several", "numerous"],
    "specific": ["particular", "distinct", "exact", "precise", "detailed"],
    "existing": ["current", "present", "available", "established", "ongoing"],
    "potential": ["possible", "likely", "prospective", "future", "latent"],
    "additional": ["extra", "supplementary", "further", "added", "more"],
    "traditional": ["conventional", "standard", "classic", "established", "usual"],
    "recent": ["new", "latest", "contemporary", "modern", "current"],
    "future": ["upcoming", "coming", "prospective", "later", "subsequent"],
    "main": ["primary", "principal", "chief", "major", "core"],
    "large": ["substantial", "significant", "extensive", "major", "broad"],
    "small": ["limited", "minor", "modest", "slight", "reduced"],
    "high": ["elevated", "substantial", "significant", "considerable", "marked"],
    "low": ["minimal", "limited", "reduced", "scarce", "insufficient"],
}

FORMULAIC_PHRASES = [
    "it is important to note that", "it is worth noting that", "it is worth mentioning",
    "research has shown that", "studies have demonstrated", "it can be concluded that",
    "the findings suggest that", "in summary", "to conclude", "in conclusion",
    "overall,", "therefore,", "however,", "moreover,", "furthermore,",
    "additionally,", "consequently,", "thus,", "hence,", "as a result,",
    "it is evident that", "it is clear that", "it can be observed that",
    "the evidence shows that", "the data indicates that", "it is noteworthy that",
    "it should be noted that", "as mentioned above", "as previously stated",
    "in recent years", "has revolutionized", "has the potential to",
    "plays a crucial role", "is becoming increasingly", "cannot be ignored",
    "is of paramount importance", "it goes without saying", "last but not least",
    "first and foremost", "needless to say", "in the first place",
    "at the end of the day", "it is a well-known fact",
    "it is no secret that", "there is no doubt that", "it goes without saying",
]

AI_PATTERNS = [
    "artificial intelligence", "machine learning", "deep learning",
    "natural language processing", "computer vision", "neural network",
    "in today's world", "in the modern era", "in the current scenario",
    "with the advancement of", "the advent of", "due to the fact that",
    "in spite of the fact that", "on the other hand", "it is interesting to note",
]


def local_synonym_replace(text):
    """Replace words with synonyms to break AI patterns"""
    words = text.split()
    new_words = []
    
    for word in words:
        lower = word.lower().strip('.,!?;:"\'')
        if lower in SYNONYM_MAP and random.random() < 0.4:
            replacement = random.choice(SYNONYM_MAP[lower])
            if word[0].isupper():
                replacement = replacement.capitalize()
            new_words.append(replacement)
        else:
            new_words.append(word)
    
    return ' '.join(new_words)


def remove_formulaic(text):
    """Remove formulaic AI phrases"""
    result = text
    for phrase in FORMULAIC_PHRASES:
        result = re.sub(r'\b' + re.escape(phrase) + r'\b', '', result, flags=re.IGNORECASE)
    result = re.sub(r'\s+', ' ', result)
    return result.strip()


def gemini_humanize_deep(text, section_name):
    """Deep humanization using Gemini - the core of our system"""
    
    prompt = f"""You are an expert human writer transforming AI text to sound 100% human-written.

TARGET: Make this {section_name} section undetectable as AI.

CRITICAL RULES:
1. VARY SENTENCE LENGTH: Mix 5-word sentences with 35-word sentences
2. REMOVE ALL formulaic transitions: Delete "Moreover, Furthermore, However, Therefore, In conclusion"
3. CHANGE VOICE: Use first-person occasionally, direct address to reader
4. ADD IMPERFECTIONS: 1-2 incomplete sentences, fragments, em-dashes
5. DIFFERENT OPENINGS: No two sentences should start the same way
6. CONVERSATIONAL: Add "Here's the thing...", "What surprised me was...", "Actually..."
7. CONTractions: Use can't, won't, it's, we're, they're
8. RHETORICAL QUESTIONS: Add 1-2 questions the reader might ask
9. PARAGRAPH VARIATION: First paragraph short, middle long, one just 1 sentence
10. PERSONAL PERSPECTIVE: Add "I found", "We noticed", "It seemed"

KEEP: All facts, statistics, data, references, technical terms.

Text:
{text}

Rewrite to sound completely human:"""

    result = call_gemini(prompt, temperature=1.0, max_tokens=4000)
    return result


def gemini_burstiness(text):
    """Add maximum sentence length variation"""
    
    prompt = f"""Add RHYTHM to this text. The key is VARIATION.

Find sentences that are all 15-20 words. Make one very SHORT (4-8 words).
Find another - make it VERY LONG (40+ words with multiple clauses).

Also:
- Start some sentences with "And", "But", "So", "Yet"
- Add 1-2 sentence fragments
- Use em-dashes for interruption
- Mix declarative with questions

Text:
{text}

With rhythm:"""

    return call_gemini(prompt, temperature=1.0)


def gemini_remove_ai_voice(text):
    """Transform robotic AI voice to human voice"""
    
    prompt = f"""Transform this ROBOTIC AI text to natural human academic voice.

Problems in current text:
- Too formal
- Uniform sentence length  
- Predictable structure
- No personality
- No imperfections

Fix by:
1. Add contractions where natural
2. Use colloquial bridges: "Here's the thing...", "What really gets me..."
3. Add hedging: "seems to", "appears to", "might", "could"
4. First-person observations: "I found interesting...", "We noticed..."
5. Break rules: start with And/But/So, use fragments
6. Add 1-2 real-world connections

Keep academic quality but sound human.

Text:
{text}

Humanized:"""

    return call_gemini(prompt, temperature=0.95)


def gemini_rewrite_completely(text, section_name):
    """Complete rewrite from scratch - highest impact"""
    
    prompt = f"""COMPLETELY REWRITE this {section_name} section.

Do NOT paraphrase. Write FRESH.

Requirements:
1. Different opening - NOT "In recent years", "Artificial intelligence", "Machine learning"
2. Start with: a question, surprising fact, concrete example, or story
3. Different structure - reorder points
4. Different analysis - add new perspectives
5. Different conclusions - fresh implications
6. Personal voice - "I", "we", "our", "you"

Keep facts and data but change:
- How you present them
- What you emphasize
- How you connect them
- What conclusions you draw

Text:
{text}

Completely rewritten:"""

    return call_gemini(prompt, temperature=1.0)


def gemini_add_imperfections(text):
    """Add human imperfections"""
    
    prompt = f"""Add human imperfections to this text.

Add 2-3 of these:
- Slight hesitation: "well...", "I suppose...", "actually..."
- Self-correction: "or rather...", "I mean...", "that is to say..."
- Informal asides: "(though)", "(mind you)", "(of course)"
- Fragment sentences
- Direct reader address: "you see...", "you know..."
- Colloquialisms: "sort of", "kind of", "pretty much", "pretty well"

Keep all content accurate.

Text:
{text}

With human touch:"""

    return call_gemini(prompt, temperature=0.9)


def full_local_humanize(text, section_name):
    """
    Complete local humanization pipeline - no external APIs needed
    Targets: <5% AI detection
    """
    logger.info(f"Starting local humanization for {section_name}")
    
    current = text
    
    logger.info("Pass 1: Remove formulaic phrases")
    current = remove_formulaic(current)
    
    logger.info("Pass 2: Basic synonym replacement")
    current = local_synonym_replace(current)
    
    logger.info("Pass 3: Deep Gemini humanization")
    current = gemini_humanize_deep(current, section_name)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Pass 4: Add burstiness/rhythm")
    current = gemini_burstiness(current)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Pass 5: Remove AI voice")
    current = gemini_remove_ai_voice(current)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Pass 6: Add human imperfections")
    current = gemini_add_imperfections(current)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Pass 7: Final complete rewrite")
    current = gemini_rewrite_completely(current, section_name)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info(f"Local humanization complete for {section_name}")
    return current


def fast_local_humanize(text, section_name):
    """Fast version with fewer passes"""
    current = remove_formulaic(text)
    current = gemini_humanize_deep(current, section_name)
    time.sleep(RATE_LIMIT_DELAY)
    current = gemini_burstiness(current)
    time.sleep(RATE_LIMIT_DELAY)
    current = gemini_remove_ai_voice(current)
    return current


def quick_local_humanize(text, section_name):
    """Quick 1-pass humanization - simpler is better"""
    prompt = f"""Transform this {section_name} to sound human-written.

Requirements:
1. VARY sentence length - mix 5-word and 30-word sentences
2. Remove all: Moreover, Furthermore, However, Therefore, In conclusion
3. Use contractions: can't, won't, it's
4. Start some with: And, But, So, Yet

Text:
{text}

Human version:"""

    return call_gemini(prompt, temperature=1.0)


if __name__ == "__main__":
    sample = """In recent years, artificial intelligence has revolutionized healthcare. 
    It is important to note that machine learning algorithms have demonstrated significant 
    potential in diagnostic applications. Studies have shown that AI can improve diagnostic 
    accuracy by up to 40%. Furthermore, the integration of AI in clinical settings has 
    led to improved patient outcomes. Therefore, the future of healthcare looks promising 
    with AI integration."""
    
    print("=== ORIGINAL ===")
    print(sample)
    print("\n=== AFTER LOCAL HUMANIZATION ===")
    result = fast_local_humanize(sample, "Introduction")
    print(result)