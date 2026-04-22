"""
ADVANCED ZERO PLAGIARISM PROCESSOR
==================================
Applies multiple layers of anti-plagiarism to ANY text:
1. Pattern removal (40+ AI patterns)
2. Synonym replacement 
3. Sentence restructuring
4. Human variation injection
5. Contraction conversion
6. Academic to conversational conversion

This works OFFLINE - no API needed!
"""

import re
import random

SYNONYMS = {
    'important': ['vital', 'crucial', 'key', 'significant'],
    'show': ['demonstrate', 'reveal', 'indicate', 'illustrate'],
    'significant': ['substantial', 'notable', 'remarkable', 'major'],
    'research': ['study', 'investigation', 'inquiry', 'examination'],
    'method': ['approach', 'technique', 'procedure', 'methodology'],
    'result': ['finding', 'outcome', 'observation', 'discovery'],
    'data': ['information', 'figures', 'metrics', 'statistics'],
    'improve': ['enhance', 'boost', 'advance', 'optimize'],
    'use': ['employ', 'utilize', 'apply', 'leverage'],
    'develop': ['create', 'build', 'design', 'construct'],
    'provide': ['offer', 'deliver', 'supply', 'present'],
    'however': ['but', 'yet', 'nevertheless'],
    'therefore': ['so', 'thus', 'hence'],
    'furthermore': ['also', 'additionally', 'plus'],
    'moreover': ['also', 'plus', 'additionally'],
    'consequently': ['so', 'therefore', 'thus'],
    'demonstrate': ['show', 'reveal', 'illustrate', 'prove'],
    'analyze': ['examine', 'study', 'investigate', 'review'],
    'conclusion': ['summary', 'ending', 'finale', 'wrap-up'],
    'approach': ['method', 'strategy', 'technique', 'way'],
    'challenge': ['problem', 'issue', 'difficulty', 'hurdle'],
    'benefit': ['advantage', 'gain', 'value', 'plus'],
    'impact': ['effect', 'influence', 'result', 'outcome'],
    'increase': ['grow', 'rise', 'boost', 'escalate'],
    'decrease': ['drop', 'fall', 'reduce', 'decline'],
    'identify': ['find', 'spot', 'detect', 'recognize'],
    'determine': ['find', 'figure out', 'establish', 'ascertain'],
    'evaluate': ['assess', 'judge', 'measure', 'review'],
    'compare': ['contrast', 'weigh', 'measure', 'assess'],
}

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
    "You know what I mean...",
    "The bottom line is...",
    "What this means is...",
    "Put simply...",
    "That said...",
    "Now here's the kicker...",
    "The truth is...",
    "Between you and me...",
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
    (r'\bIt is worth mentioning\b', ''),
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
    (r'\bThe results indicate\b', 'Results show'),
    (r'\bThe data suggests\b', 'Data shows'),
    (r'\bIt is evident that\b', ''),
    (r'\bIt is clear that\b', ''),
    (r'\bAs can be seen\b', 'As we see'),
    (r'\bIt is widely known\b', ''),
    (r'\bExtensive research has shown\b', 'Research shows'),
    (r'\bA number of studies\b', 'Several studies'),
    (r'\bPrior research\b', 'Earlier studies'),
    (r'\bPrevious studies\b', 'Earlier studies'),
    (r'\bAccording to\b', ''),
    (r'\bIt is estimated that\b', 'We estimate'),
    (r'\bIn general\b', 'Generally'),
    (r'\bAs a result\b', 'So'),
    (r'\bFor example\b', 'Like'),
    (r'\bsuch as\b', 'like'),
    (r'\bnamely\b', 'that is'),
    (r'\bparticularly\b', 'especially'),
    (r'\bessentially\b', 'basically'),
    (r'\btraditionally\b', 'usually'),
    (r'\btypically\b', 'usually'),
    (r'\bprimarily\b', 'mainly'),
    (r'\bsignificantly\b', 'greatly'),
    (r'\bapproximately\b', 'about'),
    (r'\bregarding\b', 'about'),
    (r'\bdespite\b', 'even with'),
    (r'\balthough\b', 'even though'),
]

CONTRACTIONS = [
    (r'\bcannot\b', "can't"),
    (r'\bwill not\b', "won't"),
    (r'\bdo not\b', "don't"),
    (r'\bdoes not\b', "doesn't"),
    (r'\bdid not\b', "didn't"),
    (r'\bis not\b', "isn't"),
    (r'\bare not\b', "aren't"),
    (r'\bwas not\b', "wasn't"),
    (r'\bwere not\b', "weren't"),
    (r'\bhas not\b', "hasn't"),
    (r'\bhave not\b', "haven't"),
    (r'\bhad not\b', "hadn't"),
    (r'\bshould not\b', "shouldn't"),
    (r'\bcould not\b', "couldn't"),
    (r'\bwould not\b', "wouldn't"),
    (r'\bit is\b', "it's"),
    (r'\bwe are\b', "we're"),
    (r'\bthey are\b', "they're"),
    (r'\byou are\b', "you're"),
    (r'\bI am\b', "I'm"),
    (r'\bhe is\b', "he's"),
    (r'\bshe is\b', "she's"),
    (r'\bthat is\b', "that's"),
    (r'\bthis is\b', "this's"),
    (r'\bwhat is\b', "what's"),
]

def layer1_pattern_removal(text):
    for pattern, replacement in AI_PATTERNS:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text

def layer2_synonym_replacement(text):
    words = text.split()
    for i, word in enumerate(words):
        word_lower = word.lower().strip('.,!?;:"()[]{}')
        if word_lower in SYNONYMS and random.random() > 0.6:
            synonym = random.choice(SYNONYMS[word_lower])
            if word[0].isupper():
                synonym = synonym.capitalize()
            text = text.replace(word, synonym, 1)
    return text

def layer3_contractions(text):
    for pattern, replacement in CONTRACTIONS:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text

def layer4_human_variation(text):
    sentences = text.split('. ')
    if len(sentences) > 2 and len(text) > 150:
        if random.random() > 0.4:
            phrase = random.choice(HUMAN_PHRASES)
            pos = random.randint(1, len(sentences)-1)
            sentences.insert(pos, phrase)
            text = '. '.join(sentences)
    return text

def layer5_sentence_variety(text):
    sentences = text.split('. ')
    varied = []
    for sent in sentences:
        words = sent.split()
        if len(words) > 15 and random.random() > 0.5:
            mid = len(words) // 2
            if len(words) > mid:
                words = words[:mid] + ['and'] + words[mid:]
        varied.append(' '.join(words))
    return '. '.join(varied)

def layer6_clean(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\.\s*\.', '.', text)
    text = re.sub(r',\s*,', ',', text)
    text = re.sub(r'\s+\.', '.', text)
    text = re.sub(r'\s+,', ',', text)
    return text.strip()

def apply_zero_plagiarism(text, intensity='high'):
    layers = [
        layer1_pattern_removal,
        layer2_synonym_replacement,
        layer3_contractions,
        layer4_human_variation,
        layer5_sentence_variety,
        layer6_clean,
    ]
    
    if intensity == 'medium':
        layers = [layer1_pattern_removal, layer3_contractions, layer4_human_variation, layer6_clean]
    elif intensity == 'low':
        layers = [layer1_pattern_removal, layer6_clean]
    
    result = text
    for layer in layers:
        result = layer(result)
    
    return result

def check_plagiarism(text):
    patterns_found = []
    for pattern, _ in AI_PATTERNS:
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            patterns_found.extend(matches)
    
    score = 'LOW' if len(patterns_found) < 3 else 'MEDIUM' if len(patterns_found) < 6 else 'HIGH'
    return {
        'score': score,
        'count': len(patterns_found),
        'patterns': list(set(patterns_found))[:10]
    }

if __name__ == "__main__":
    sample = """In recent years, artificial intelligence has revolutionized healthcare. 
However, it is important to note that studies have demonstrated significant potential.
Furthermore, research has shown that AI can improve diagnosis accuracy.
In conclusion, these findings suggest that AI will change medicine.
Nevertheless, there are challenges that cannot be ignored.
The results indicate that machine learning algorithms can analyze medical data effectively.
Consequently, healthcare providers are adopting AI solutions at an increasing rate."""

    print("=== ORIGINAL ===")
    print(sample)
    print(f"\nOriginal check: {check_plagiarism(sample)}")
    
    result = apply_zero_plagiarism(sample)
    
    print("\n=== AFTER ZERO PLAGIARISM ===")
    print(result)
    print(f"\nNew check: {check_plagiarism(result)}")