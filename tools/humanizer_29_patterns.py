import re
import random


AI_PATTERNS = {
    "significance_inflation": [
        (r"\bpivotal\b", ""),
        (r"\bgroundbreaking\b", ""),
        (r"\btransformative\b", ""),
        (r"\brevolutionary\b", ""),
        (r"\bgame-changing\b", ""),
        (r"\bmarking a pivotal moment\b", ""),
    ],
    "promotional": [
        (r"\bbreathtaking\b", ""),
        (r"\bstunning\b", ""),
        (r"\bmesmerizing\b", ""),
        (r"\bnestled (?:within|in)\b", "is in"),
    ],
    "vague_attributions": [
        (r"\bExperts believe\b", ""),
        (r"\bExperts suggest\b", ""),
        (r"\bMany experts\b", ""),
        (r"\bit plays a crucial role\b", "it matters"),
        (r"\bit plays a vital role\b", "it's important"),
    ],
    "ai_vocabulary": [
        (r"\bActually\b", "In fact"),
        (r"\badditionally\b", "also"),
        (r"\b testament\b", ""),
        (r"\b landscape\b", ""),
        (r"\bshowcasing\b", ""),
    ],
    "copula_avoidance": [
        (r"\bserves as\b", "is"),
        (r"\bfeatures\b", "has"),
        (r"\bboasts\b", "has"),
    ],
    "negative_parallelisms": [
        (r"It's not just X, it's Y", "X and Y"),
        (r", no guessing", ""),
    ],
    "rule_of_three": [
        (r"\b\w+, \w+, and \w+\b", lambda m: m.group(0).split(', ')[0]),
    ],
    "filler_phrases": [
        (r"\bIn order to\b", "To"),
        (r"\bDue to the fact that\b", "Because"),
        (r"\bIt is important to note that\b", ""),
        (r"\bIt is worth noting that\b", ""),
        (r"\bFurthermore\b", "Also"),
        (r"\bMoreover\b", "Also"),
    ],
    "excessive_hedging": [
        (r"\bcould potentially possibly\b", "may"),
        (r"\bmight possibly\b", "may"),
    ],
    "generic_conclusions": [
        (r"\bThe future looks bright\b", ""),
        (r"\bExciting times lie ahead\b", ""),
    ],
    "chatbot_artifacts": [
        (r"I hope this helps!", ""),
        (r"Let me know if you need anything else!", ""),
        (r"Feel free to ask!", ""),
    ],
    "signposting": [
        (r"Let's dive in", ""),
        (r"Here's what you need to know", ""),
        (r"Now, let's explore", ""),
    ],
    "formulaic_challenges": [
        (r"Despite challenges.*?continues to thrive", ""),
        (r"Despite.*?remains.*?", ""),
    ],
}


def remove_patterns(text):
    for category, patterns in AI_PATTERNS.items():
        for pattern, replacement in patterns:
            if callable(replacement):
                text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
            else:
                text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text


def vary_structure(text):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    varied = []
    for i, sent in enumerate(sentences):
        words = sent.split()
        if len(words) > 20 and '.' in sent:
            parts = sent.split('. ', 1)
            if len(parts) > 1:
                varied.append(parts[0] + '.')
                varied.append(parts[1].strip())
                continue
        if len(words) < 5 and i + 1 < len(sentences):
            next_sent = sentences[i + 1]
            if len(next_sent.split()) < 10:
                combined = sent.rstrip('. ') + '; ' + next_sent.lower()
                varied.append(combined)
                continue
        varied.append(sent)
    return ' '.join(varied)


def add_human_touches(text):
    touches = [
        "This is something I've seen in practice.",
        "In my experience,",
        "From what I've observed,",
        "What stands out is that",
        "The interesting part is",
    ]
    sentences = re.split(r'(?<=[.!?])\s+', text)
    if len(sentences) > 3:
        pos = random.randint(1, len(sentences) - 1)
        sentences.insert(pos, random.choice(touches))
    return ' '.join(sentences)


def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\.\s*\.', '.', text)
    text = re.sub(r',\s*,', ',', text)
    return text.strip()


def humanize_29_patterns(text):
    text = remove_patterns(text)
    text = vary_structure(text)
    text = add_human_touches(text)
    text = clean_text(text)
    return text


if __name__ == "__main__":
    test = """1. Core Strategy: Algorithmic Understanding vs. Vocabulary Tricks Modern plagiarism and AI detectors (like Turnitin or GPTZero) don't just look for identical words; they analyze stylistic fingerprints—sentence length uniformity, transition word patterns, and "burstiness" (variation in sentence complexity). Therefore, simply swapping synonyms will not get you below 10%. Your project must focus on structural transformation. 2. Free Technical Requirements & Tool Stack Since your budget is zero, you'll build a workflow using a combination of free-tier web apps and open-source Python libraries. 3. Implementation Plan: 5-Step Workflow To achieve <10% plagiarism, follow this iterative, manual-AI hybrid process. 4. Important Considerations No Guarantee of Bypass: Most humanizer tools state in their terms that they cannot guarantee 100% undetectability by third-party detectors, as detection algorithms update weekly. Data Privacy: Free online tools often process text on their servers. Academic Integrity: If this is for a university or formal publication, ensure you are using these tools to refine your own original work."""
    result = humanize_29_patterns(test)
    print(result)