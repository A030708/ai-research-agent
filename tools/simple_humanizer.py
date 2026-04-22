"""
Simple Humanizer - Key insight: LESS is MORE

Too many passes = MORE robotic = higher detection
Just 2 smart passes = best results
"""

import time
from utils.gemini_helper import call_gemini
from config import RATE_LIMIT_DELAY


def single_humanize(text, section_name):
    """
    Single smart humanization pass
    """
    prompt = f"""You are a human academic writer. Transform this {section_name} section.

CRITICAL: AI detectors look for UNIFORM sentence length. Your job is VARIATION.

Do this NOW:
1. Find sentences that are all 15-20 words - make ONE very SHORT (4-8 words)
2. Find another - make it LONG (35-45 words with clauses)
3. Delete ALL of these: Moreover, Furthermore, However, Therefore, In conclusion, 
   It is important to note, Research has shown, Studies have demonstrated
4. Start some sentences with: And, But, So, Yet, What if
5. Use contractions: can't, won't, it's, we're
6. Add 1 personal observation: "I found", "We noticed", "It seemed"

KEEP: All facts, statistics, references.

Text:
{text}

Human version:"""

    return call_gemini(prompt, temperature=1.0, max_tokens=4000)


def quick_humanize(text):
    """Quick single pass for speed"""
    
    prompt = f"""Rewrite as a human would write.

Make sentences vary in length. Mix short punchy ones with longer thoughtful ones.
Remove all formal transitions.
Start some sentences with And, But, So.

Text:
{text}

Human:"""

    return call_gemini(prompt, temperature=1.0)


if __name__ == "__main__":
    sample = """In recent years, artificial intelligence has revolutionized healthcare. 
    It is important to note that machine learning algorithms have demonstrated significant 
    potential in diagnostic applications. Studies have shown that AI can improve diagnostic 
    accuracy by up to 40%. Furthermore, the integration of AI in clinical settings has 
    led to improved patient outcomes. Therefore, the future of healthcare looks promising."""
    
    print("=== ORIGINAL ===")
    print(sample)
    print("\n=== AFTER SIMPLE HUMANIZATION ===")
    result = quick_humanize(sample)
    print(result)