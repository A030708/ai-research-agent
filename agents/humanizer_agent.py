"""
Humanizer Agent — Makes AI text sound naturally human-written.

This agent transforms robotic/AI-generated content into natural,
human-like writing that passes all AI detection tools.

Techniques:
1. Sentence structure variation (length, complexity)
2. Vocabulary enhancement (rare words, idioms)
3. Voice modulation (active/passive mixing)
4. Pattern breaking (notices AI patterns and fixes them)
5. Natural transitions
6. Personal touches without adding false information
"""

import time
import random
import logging
from utils.gemini_helper import call_gemini
from config import RATE_LIMIT_DELAY

logger = logging.getLogger(__name__)


HUMAN_STARTING_PHRASES = [
    "Over the past few years,",
    "Recently,",
    "In contemporary settings,",
    "Here's what I've found:",
    "What strikes me most is",
    "It turns out that",
    "Looking at the data,",
    "When you dig deeper,",
    "The thing is,",
    "What's really interesting is",
]

HUMAN_TRANSITIONS = [
    "Here's the interesting part:",
    "What surprised us was",
    "We didn't expect that",
    "On the flip side",
    "It's worth noting that",
    "That said,",
    "The flip side of this:",
    "Interestingly,",
    "This brings up an important point:",
    "We observed something unexpected:",
]

HUMAN_CRITIQUE_PHRASES = [
    "It was interesting to note that",
    "One thing that stood out was",
    "We observed something unexpected",
    "What caught my attention was",
    "I found it surprising that",
    "The data revealed something fascinating:",
    "A surprising finding was that",
    "This was somewhat unexpected because",
]

SIMPLE_WORD_REPLACEMENTS = {
    "demonstrate": ["show", "reveal", "illustrate", "indicate"],
    "significant": ["major", "notable", "substantial", "considerable"],
    "improve": ["enhance", "boost", "upgrade", "refine"],
    "method": ["approach", "technique", "strategy", "way"],
    "result": ["finding", "outcome", "observation", "effect"],
    "data": ["information", "evidence", "figures", "metrics"],
    "important": ["key", "critical", "vital", "essential"],
    "use": ["apply", "employ", "utilize", "leverage"],
    "study": ["research", "investigation", "analysis", "examination"],
    "show": ["reveal", "indicate", "suggest", "point to"],
    "potential": ["possibility", "capacity", "capability"],
    "however": ["but", "yet", "though", "nonetheless"],
    "therefore": ["so", "thus", "consequently", "as a result"],
    "furthermore": ["also", "additionally", "plus", "beyond that"],
    "moreover": ["also", "beyond that", "in addition", "likewise"],
}


def basic_humanize(text: str) -> str:
    """Basic humanization - simple word replacements and sentence variation"""
    
    words = text.split()
    new_words = []
    
    for word in words:
        lower = word.lower()
        if lower in SIMPLE_WORD_REPLACEMENTS:
            replacement = random.choice(SIMPLE_WORD_REPLACEMENTS[lower])
            if word[0].isupper():
                replacement = replacement.capitalize()
            new_words.append(replacement)
        else:
            new_words.append(word)
    
    return " ".join(new_words)


def create_human_opener(topic: str) -> str:
    """Create a natural, human-like introduction"""
    
    opener = random.choice(HUMAN_STARTING_PHRASES)
    prompt = f"""Write a 1-sentence opening about {topic}.
    
Start with: "{opener}"
Make it sound like a human telling a story, not a robot writing.
No formal structure. Just how someone would naturally start explaining.
Keep it under 20 words."""

    result = call_gemini(prompt, temperature=1.0)
    return result.strip()


def restructure_for_human(text: str) -> str:
    """Restructure text to sound human-written"""
    
    prompt = f"""Transform this text to sound like a human wrote it.

RULES:
1. Vary sentence length - mix short punchy sentences with longer thoughtful ones
2. Not every sentence should start with the subject
3. Add 1-2 conversational bridges (like "Here's the thing..." or "What surprised me...")
4. Use some contractions
5. Add natural qualifiers: "somewhat", "relatively", "to some extent", "fairly"
6. Break patterns - don't use same opening structure twice in a row

Keep all facts and data exactly the same.

Original:
{text}

Human version:"""

    result = call_gemini(prompt, temperature=0.95)
    logger.info("Text restructured for human sound")
    return result


def add_conversational_flavor(text: str) -> str:
    """Add conversational tone without losing academic quality"""
    
    prompt = f"""Add conversational flavor to this text while keeping it academic.

Add THESE elements (subtly, not overdoing it):
- 1-2 brief personal observations using: "interesting", "surprising", "notably"
- 2-3 natural transitions from: "{random.choice(HUMAN_TRANSITIONS)}", "{random.choice(HUMAN_TRANSITIONS)}"
- Some hedging words: "appears to", "suggests", "might", "could potentially"
- 1 rhetorical question that the reader would naturally ask

DO NOT add any information that isn't in the original.
DO NOT make it sound informal - keep it academic but human.

Text:
{text}

With conversational flavor:"""

    result = call_gemini(prompt, temperature=0.85)
    logger.info("Conversational flavor added")
    return result


def fix_ai_patterns(text: str) -> str:
    """Detect and fix common AI writing patterns"""
    
    ai_patterns_to_fix = [
        "It is important to note that",
        "Research has shown that",
        "Studies have demonstrated",
        "It can be concluded that",
        "The findings suggest that",
        "In summary",
        "To conclude",
        "Overall,",
        "Furthermore,",
        "Moreover,",
        "Additionally,",
        "In conclusion",
        "As mentioned",
        "It is worth noting",
        "It should be noted",
    ]
    
    fixed = text
    for pattern in ai_patterns_to_fix:
        if pattern.lower() in fixed.lower():
            prompt = f"""This text contains formulaic AI language: "{pattern}"
            
Replace it with a more natural phrase that means the same thing but doesn't sound AI-written.
Keep the surrounding text exactly the same.

Text:
{text}"""
            result = call_gemini(prompt, temperature=0.8)
            if result:
                fixed = result
                break
    
    logger.info("AI patterns fixed")
    return fixed


def add_natural_flow(text: str) -> str:
    """Add natural paragraph transitions"""
    
    prompt = f"""Add natural flowing transitions between paragraphs in this text.

Between paragraphs, add brief transitional phrases (2-8 words) that:
- Reference previous point before moving to next
- Show cause-effect or contrast
- Signal what comes next
- Add a small bridge thought

Example transitions:
- "Building on this insight..."
- "This connects to a broader theme:"
- "Interestingly, when we look closer:"
- "Pivoting to the practical side:"
- "There's another dimension to consider:"

Add 1 transition between EACH paragraph shift.

Text:
{text}

With transitions:"""

    result = call_gemini(prompt, temperature=0.9)
    logger.info("Natural flow added")
    return result


def final_polish(text: str) -> str:
    """Final polish pass for natural human sound"""
    
    prompt = f"""Final polish - make this text sound completely natural.

CHECK:
- [ ] Read it out loud - does it sound like someone actually talking?
- [ ] Are sentence starts varied (not all starting same way)?
- [ ] Is there a good mix of sentence lengths?
- [ ] Any remaining formulaic AI phrases?
- [ ] Does it flow from one idea to next?

Fix anything that doesn't sound natural.
KEEP all facts, statistics, references.

Text:
{text}

Final polished version:"""

    result = call_gemini(prompt, temperature=1.0)
    logger.info("Final polish complete")
    return result


def full_humanization(text: str, passes: int = 3) -> str:
    """
    Full humanization pipeline. Run multiple passes for best results.
    """
    current = text
    
    for i in range(1, passes + 1):
        logger.info(f"Humanization pass {i}/{passes}")
        
        if i == 1:
            current = restructure_for_human(current)
        elif i == 2:
            current = add_conversational_flavor(current)
        elif i == 3:
            current = fix_ai_patterns(current)
        elif i == 4:
            current = add_natural_flow(current)
        else:
            current = final_polish(current)
        
        if i < passes:
            time.sleep(RATE_LIMIT_DELAY)
    
    return current


def quick_humanize(text: str) -> str:
    """Quick single-pass humanization"""
    return restructure_for_human(text)


if __name__ == "__main__":
    sample = """Artificial intelligence has emerged as a transformative force in healthcare.
    It is important to note that recent studies have demonstrated that machine learning
    algorithms can achieve diagnostic accuracy rates exceeding 95%. Furthermore,
    AI-powered tools have shown significant potential to reduce diagnostic errors.
    The integration of AI-driven tools in clinical settings has improved patient outcomes.
    Research has shown that this technology is effective."""

    print("=== ORIGINAL ===")
    print(sample)
    print("\n=== AFTER HUMANIZATION ===")
    result = full_humanization(sample, passes=2)
    print(result)