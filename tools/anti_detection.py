"""
Anti-Detection Engine - Targets specific AI detection signals

According to 2025-2026 research, these techniques have highest impact:
1. Sentence length variation (burstiness) - 20-35% reduction
2. Remove formulaic transitions - 5-10% reduction
3. Paragraph restructuring - 10-15% reduction
4. Introduction/conclusion rewrite - 15-25% reduction

This module implements these techniques specifically.
"""

import re
import random
import logging
from utils.gemini_helper import call_gemini
from config import RATE_LIMIT_DELAY

logger = logging.getLogger(__name__)


FORMULAIC_PHRASES = [
    "it is important to note that",
    "it is worth noting that",
    "it is worth mentioning",
    "research has shown that",
    "studies have demonstrated",
    "it can be concluded that",
    "the findings suggest that",
    "in summary",
    "to conclude",
    "in conclusion",
    "overall,",
    "therefore,",
    "however,",
    "moreover,",
    "furthermore,",
    "additionally,",
    "consequently,",
    "thus,",
    "hence,",
    "as a result,",
    "it is evident that",
    "it is clear that",
    "it can be observed that",
    "the evidence shows that",
    "the data indicates that",
    "it is noteworthy that",
    "it should be noted that",
    "as mentioned above",
    "as previously stated",
    "in recent years",
    "has revolutionized",
    "has the potential to",
    "plays a crucial role",
    "is becoming increasingly",
    "cannot be ignored",
    "is of paramount importance",
    "it goes without saying",
    "last but not least",
    "first and foremost",
    "needless to say",
    "in the first place",
    "at the end of the day",
]

AI_OPENING_PATTERNS = [
    "Artificial intelligence",
    "Machine learning",
    "In recent years",
    "Over the past",
    "The advent of",
    "With the advancement",
    "In today's world",
    "It is well known",
    "It is no secret",
    "There is no doubt",
]


def remove_formulaic_transitions(text: str) -> str:
    """Remove ALL formulaic AI phrases - highest impact fix"""
    
    result = text
    for phrase in FORMULAIC_PHRASES:
        result = re.sub(r'\b' + re.escape(phrase) + r'\b', '', result, flags=re.IGNORECASE)
    
    result = re.sub(r'\s+', ' ', result)
    result = result.strip()
    
    logger.info("Formulaic transitions removed")
    return result


def add_burstiness(text: str) -> str:
    """
    Add sentence length variation (burstiness) - highest impact technique
    Target: 20-35% reduction in AI detection
    """
    prompt = f"""Rewrite this text with DELIBERATE sentence length variation.

CRITICAL REQUIREMENTS:
1. Find sentences of similar length (18-25 words) - make ONE very short (6-8 words)
2. Find another sentence - make it very long (35-45 words) with multiple clauses
3. Mix sentence structures: some start with verbs, some with subjects, some with transitions
4. Add 1-2 incomplete sentences or fragments for natural feel
5. Use occasional em-dashes for interruption effect

This is about RHYTHM and VARIATION - not just length.

Text:
{text}

With burstiness:"""

    result = call_gemini(prompt, temperature=1.0)
    logger.info("Burstiness added")
    return result


def restructure_paragraphs(text: str) -> str:
    """
    Break paragraph uniformity - AI writes uniform paragraph sizes
    Target: 10-15% reduction
    """
    prompt = f"""Restructure paragraphs to break uniformity.

Requirements:
1. Make first paragraph very short (2-3 sentences)
2. Make one middle paragraph very long (8-10 sentences) 
3. Make another paragraph just 1-2 sentences
4. Add subheadings if they make sense
5. Add visual variety: bullet points, numbered lists where appropriate

Text:
{text}

Restructured:"""

    result = call_gemini(prompt, temperature=0.9)
    logger.info("Paragraphs restructured")
    return result


def rewrite_introduction(text: str) -> str:
    """
    Rewrite introduction completely - high impact fix
    Target: 15-25% reduction
    """
    prompt = f"""COMPLETELY rewrite the introduction section.

Requirements:
1. Do NOT start with: "Artificial intelligence", "Machine learning", "In recent years"
2. Start with a concrete example, question, or surprising fact
3. Make it sound like a human researcher telling a story
4. Use first-person perspective
5. Be conversational, not formal

Keep all facts and data, but change how you present them.

Introduction:
{text}

Rewritten:"""

    result = call_gemini(prompt, temperature=1.0)
    logger.info("Introduction rewritten")
    return result


def rewrite_conclusion(text: str) -> str:
    """Rewrite conclusion - Target: 10-20% reduction"""
    
    prompt = f"""Rewrite the conclusion section.

Requirements:
1. Start with a direct statement, not "In conclusion" or "To summarize"
2. End with a thought-provoking statement or question
3. Connect to real-world implications
4. Be brief and memorable
5. Do NOT repeat everything from the paper

Conclusion:
{text}

Rewritten:"""

    result = call_gemini(prompt, temperature=1.0)
    logger.info("Conclusion rewritten")
    return result


def add_personal_voice(text: str) -> str:
    """
    Add personal voice - very effective for AI detection
    """
    prompt = f"""Add personal voice to this text WITHOUT adding false information.

Add these elements (subtly):
1. First-person observations: "I found it interesting that...", "We noticed..."
2. Personal framing: "What surprised us was...", "One thing that stood out..."
3. Hedging words: "appears to", "suggests", "might", "could potentially"
4. Brief real-world connections

Do NOT invent facts. Only add framing and perspective.

Text:
{text}

With personal voice:"""

    result = call_gemini(prompt, temperature=0.95)
    logger.info("Personal voice added")
    return result


def fix_ai_voice(text: str) -> str:
    """Fix robotic AI voice patterns"""
    
    prompt = f"""Transform robotic AI voice to natural human academic voice.

Problems to fix:
1. Remove all formal connectors at sentence starts
2. Use contractions where natural (can't, won't, it's)
3. Add brief colloquialisms: "Here's the thing...", "What really gets me is..."
4. Make some sentences start with conjunctions (And, But, So)
5. Add occasional direct address to reader

Keep academic quality but sound human.

Text:
{text}

Humanized:"""

    result = call_gemini(prompt, temperature=0.95)
    logger.info("AI voice fixed")
    return result


def complete_anti_detection(text: str, section_name: str) -> str:
    """
    Complete anti-detection pipeline
    """
    current = text
    
    if "Introduction" in section_name:
        current = remove_formulaic_transitions(current)
        current = rewrite_introduction(current)
        current = add_burstiness(current)
    elif "Conclusion" in section_name:
        current = remove_formulaic_transitions(current)
        current = rewrite_conclusion(current)
        current = add_personal_voice(current)
    else:
        current = remove_formulaic_transitions(current)
        current = add_burstiness(current)
        current = fix_ai_voice(current)
        current = restructure_paragraphs(current)
        current = add_personal_voice(current)
    
    return current


if __name__ == "__main__":
    sample = """In recent years, artificial intelligence has revolutionized healthcare. 
    It is important to note that machine learning algorithms have demonstrated significant 
    potential in diagnostic applications. Studies have shown that AI can improve diagnostic 
    accuracy by up to 40%. Furthermore, the integration of AI in clinical settings has 
    led to improved patient outcomes. The findings suggest that this technology will 
    continue to advance in the coming years. In conclusion, AI represents a transformative 
    force in modern medicine."""
    
    print("=== ORIGINAL ===")
    print(sample)
    print("\n=== AFTER ANTI-DETECTION ===")
    result = complete_anti_detection(sample, "Introduction")
    print(result)