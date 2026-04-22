"""
Simple Humanizer - Uses rule-based approach
"""
from tools.research_paper_humanizer import humanize_research_paper
import json

def humanize(text, intensity=2):
    """Humanize text using the comprehensive humanizer"""
    return humanize_research_paper(text, passes=intensity)

def batch_humanize(texts, intensity=2):
    """Humanize multiple texts"""
    return [humanize(text, intensity) for text in texts]

if __name__ == "__main__":
    # Test texts
    test_texts = [
        "Modern plagiarism and AI detectors don't just look for identical words; they analyze stylistic fingerprints. Simply swapping synonyms will not get you below 10%.",
        "Artificial intelligence has revolutionized healthcare. However, it is important to note that studies have demonstrated significant potential.",
        "In recent years, machine learning has transformed various industries. The technology has been featured in major publications.",
    ]
    
    print("="*70)
    print("HUMANIZER TEST")
    print("="*70)
    
    for i, text in enumerate(test_texts):
        result = humanize(text)
        print(f"\n--- Example {i+1} ---")
        print(f"Original: {text}")
        print(f"Humanized: {result}")
        print("-"*70)
    
    # Interactive mode
    print("\n\nEnter text to humanize (or 'quit' to exit):")
    while True:
        text = input("\n> ")
        if text.lower() == 'quit':
            break
        print(f"\nHumanized: {humanize(text)}")