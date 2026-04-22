"""
Unified Humanizer - FIXED VERSION
"""

import re
import random


SYNONYMS = {
    "important": ["vital", "significant", "key", "critical"],
    "show": ["demonstrate", "illustrate", "reveal"],
    "find": ["discover", "identify", "determine"],
    "use": ["utilize", "employ", "apply"],
    "problem": ["issue", "challenge"],
    "result": ["outcome", "effect"],
    "change": ["alter", "modify"],
    "increase": ["boost", "enhance"],
    "decrease": ["reduce", "lower"],
    "however": ["but", "yet"],
    "therefore": ["so", "thus"],
    "also": ["plus", "additionally"],
    "because": ["since", "as"],
    "many": ["numerous", "various"],
}

AI_PHRASES = [
    (r"\bFurthermore\b", "Also"),
    (r"\bMoreover\b", "Also"),
    (r"\bHowever\b", "But"),
    (r"\bTherefore\b", "So"),
    (r"\bConsequently\b", "So"),
    (r"\bNevertheless\b", "But"),
    (r"\bAdditionally\b", "Plus"),
    (r"\bIn conclusion\b", "Overall"),
    (r"\bIn summary\b", "Overall"),
    (r"\bIt is important to note\b", ""),
    (r"\bIt is worth noting\b", ""),
    (r"\bplays a crucial role\b", "matters"),
    (r"\bhas revolutionized\b", "has changed"),
    (r"\bin recent years\b", "Recently"),
    (r"\bFirst and foremost\b", "Mainly"),
    (r"\bOn the other hand\b", "But"),
]

AI_TRAP = ["delve", "tapestry", "testament", "realm", "crucial", "multifaceted", "paradigm"]

OWN_VOICE = ["nuance", "perspective", "viewpoint", "insight", "observation"]


def fix_text(text):
    # Fix spacing
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\s+([.,!?])', r'\1', text)
    return text.strip()


def remove_ai_phrases(text):
    for pattern, replacement in AI_PHRASES:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text


def remove_ai_trap(text):
    for word in AI_TRAP:
        text = re.sub(r'\b' + word + r'\b', '', text, flags=re.IGNORECASE)
    return text


def replace_synonyms(text):
    words = text.split()
    result = []
    for word in words:
        clean = word.lower().strip('.,!?;:"()[]')
        if clean in SYNONYMS and random.random() > 0.6:
            replacement = random.choice(SYNONYMS[clean])
            if word[0].isupper():
                replacement = replacement.capitalize()
            result.append(replacement)
        else:
            result.append(word)
    return ' '.join(result)


def add_contractions(text):
    contractions = [
        (r"\bcannot\b", "can't"),
        (r"\bwill not\b", "won't"),
        (r"\bdo not\b", "don't"),
        (r"\bit is\b", "it's"),
    ]
    for pattern, replacement in contractions:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text


def add_own_voice(text):
    if random.random() < 0.3:
        voice = random.choice(OWN_VOICE)
        text = text.rstrip('.') + f', {voice}.'
    return text


def vary_sentences(text):
    # First, ensure clean sentence splitting (keep the period marker)
    text = text.replace('. ', '.|')
    text = text.replace('! ', '!|')
    text = text.replace('? ', '?|')
    
    sentences = [s.strip() for s in text.split('|') if s.strip()]
    result = []
    i = 0
    
    while i < len(sentences):
        sent = sentences[i]
        words = sent.split()
        
        # Skip empty
        if not sent.strip():
            i += 1
            continue
        
        # Skip if looks like duplicate
        if i > 0 and sent.lower().rstrip('.!?') == sentences[i-1].lower().rstrip('.!?'):
            i += 1
            continue
        
        # Split long sentences
        if len(words) > 20 and '. ' in sent:
            parts = sent.split('. ', 1)
            if len(parts) == 2 and len(parts[0].split()) > 8:
                result.append(parts[0] + '.')
                remaining = parts[1].strip()
                if remaining:
                    result.append(remaining.capitalize())
                i += 1
                continue
        
        # Combine short sentences
        if len(words) < 6 and i + 1 < len(sentences):
            next_sent = sentences[i + 1]
            if next_sent.strip() and len(next_sent.split()) < 10:
                combined = sent.rstrip('.!?') + '; ' + next_sent.lower()
                result.append(combined)
                i += 2
                continue
        
        # Ensure period at end
        if sent and sent[-1] not in '.!?':
            sent = sent + '.'
        result.append(sent)
        i += 1
    
    return ' '.join(result)


def humanize_unified(text, passes=2):
    for _ in range(passes):
        text = remove_ai_phrases(text)
        text = remove_ai_trap(text)
        text = replace_synonyms(text)
        text = add_contractions(text)
        text = vary_sentences(text)
        text = add_own_voice(text)
        text = fix_text(text)
    
    return text


if __name__ == "__main__":
    test = "Modern plagiarism and AI detectors don't just look for identical words. They analyze stylistic fingerprints. Simply swapping synonyms will not get you below 10%. Furthermore, this is crucial for your project."
    result = humanize_unified(test, passes=2)
    print("Original:", test)
    print("Humanized:", result)