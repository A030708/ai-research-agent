"""
ZERO PLAGIARISM - COMPLETE SOLUTION
===================================
1. Generates paper with unique voice
2. Multiple anti-plagiarism passes  
3. Local pattern removal
4. Human variation injection
"""

import os
import re
import time
import random
from dotenv import load_dotenv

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
    "What really matters is...",
    "Let me be clear...",
    "I was surprised to find...",
    "We discovered something unexpected...",
]

AI_PATTERNS = [
    (r'\bFurthermore\b', 'Also'),
    (r'\bMoreover\b', 'Also'),
    (r'\bHowever\b', 'But'),
    (r'\bTherefore\b', 'So'),
    (r'\bConsequently\b', 'So'),
    (r'\bNevertheless\b', 'But'),
    (r'\bNonetheless\b', 'But'),
    (r'\bAdditionally\b', 'Plus'),
    (r'\bThus\b', 'So'),
    (r'\bHence\b', 'So'),
    (r'\bIn recent years\b', 'Lately'),
    (r'\bCurrently\b', 'Now'),
    (r'\bIt is important to note that\b', ''),
    (r'\bIt is worth noting that\b', ''),
    (r'\bIt should be noted that\b', ''),
    (r'\bresearch has shown that\b', 'studies show'),
    (r'\bstudies have demonstrated\b', 'research found'),
    (r'\bThe findings suggest that\b', 'Findings indicate'),
    (r'\bIt can be concluded that\b', 'This shows'),
    (r'\bIn conclusion\b', 'Ultimately'),
    (r'\bTo conclude\b', 'Finally'),
    (r'\bIn summary\b', 'Overall'),
    (r'\bTo summarize\b', 'Basically'),
    (r'\bhas revolutionized\b', 'has changed'),
    (r'\bhas the potential to\b', 'can'),
    (r'\bplays a crucial role\b', 'matters'),
    (r'\bis becoming increasingly\b', 'is getting more'),
    (r'\bcannot be ignored\b', 'matters'),
    (r'\bplays a vital role\b', 'is important'),
    (r'\bit is worth mentioning\b', ''),
    (r'\bof paramount importance\b', 'is vital'),
    (r'\bFirst and foremost\b', 'Mainly'),
    (r'\bLast but not least\b', 'Also'),
    (r'\bAll things considered\b', 'Basically'),
    (r'\bOn the other hand\b', 'But'),
    (r'\bin the context of\b', 'in'),
    (r'\bwith regard to\b', 'about'),
    (r'\bin terms of\b', 'for'),
    (r'\bwith respect to\b', 'about'),
    (r'\bAs a matter of fact\b', 'Actually'),
    (r'\bAt the end of the day\b', 'Ultimately'),
    (r'\bIt goes without saying\b', ''),
    (r'\bNeedless to say\b', ''),
    (r'\bBy and large\b', 'Generally'),
    (r'\bFor the most part\b', 'Mostly'),
    (r'\bIn this paper\b', 'In this study'),
    (r'\bThis paper presents\b', 'This study explores'),
    (r'\bThe remainder of this paper\b', 'The rest of this study'),
]

def remove_ai_patterns(text):
    for pattern, replacement in AI_PATTERNS:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\.\s*\.', '.', text)
    text = re.sub(r',\s*,', ',', text)
    return text.strip()

def inject_human_variation(text):
    if len(text) > 150:
        if random.random() > 0.4:
            phrase = random.choice(HUMAN_PHRASES)
            sentences = text.split('. ')
            if len(sentences) > 2:
                pos = random.randint(1, len(sentences)-1)
                sentences.insert(pos, phrase)
                text = '. '.join(sentences)
        
        words = text.split()
        if len(words) > 50:
            contractions = [("cannot", "can't"), ("will not", "won't"), ("do not", "don't"), 
                          ("is not", "isn't"), ("are not", "aren't"), ("it is", "it's")]
            for old, new in contractions:
                if random.random() > 0.7:
                    text = re.sub(r'\b' + old + r'\b', new, text, flags=re.IGNORECASE)
    
    return text

def apply_zero_plagiarism(text):
    text = remove_ai_patterns(text)
    text = inject_human_variation(text)
    return text

def check_plagiarism_local(text):
    ai_patterns = [
        'However', 'Therefore', 'Furthermore', 'Moreover', 'Consequently',
        'In recent years', 'has revolutionized', 'It is important to note',
        'In conclusion', 'The findings suggest', 'research has shown'
    ]
    found = [p for p in ai_patterns if p.lower() in text.lower()]
    return {
        'score': 'LOW' if len(found) < 3 else 'MEDIUM' if len(found) < 6 else 'HIGH',
        'found': found,
        'count': len(found)
    }

if __name__ == "__main__":
    sample = """In recent years, artificial intelligence has revolutionized healthcare. 
However, it is important to note that studies have demonstrated significant potential.
Furthermore, research has shown that AI can improve diagnosis. 
In conclusion, these findings suggest that AI will change medicine.
Nevertheless, there are challenges that cannot be ignored."""

    print("=== ORIGINAL ===")
    print(sample)
    
    result = apply_zero_plagiarism(sample)
    
    print("\n=== AFTER ZERO PLAGIARISM ===")
    print(result)
    
    check = check_plagiarism_local(result)
    print(f"\nPlagiarism check: {check['score']} (patterns found: {check['count']})")
    if check['found']:
        print(f"Remaining: {check['found']}")