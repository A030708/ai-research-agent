"""
UNIFIED HUMANIZER - All Techniques Combined
"""

import re
import random
from typing import List, Dict


# ==================== CATEGORY 1: STANCE MARKERS ====================
HEDGING = ["suggests", "indicates", "appears", "tends", "implies", "potentially", "presumably"]
BOOSTING = ["demonstrates", "establishes", "confirms", "validates", "underscores", "unequivocally"]
CONTRAST = ["conversely", "nevertheless", "albeit", "notwithstanding", "in contrast to", "diverging from"]

# ==================== CATEGORY 2: REPORTING VERBS ====================
NEUTRAL_REPORTING = ["notes", "observes", "states", "comments", "remarks"]
INTERPRETIVE = ["posits", "theorizes", "hypothesizes", "postulates", "contends"]
CRITICAL = ["challenges", "refutes", "disputes", "questions", "problematizes"]

# ==================== CATEGORY 3: CONNECTORS ====================
CAUSATION = ["thereby", "thus", "consequently", "stemming from", "attributable to"]
ADDITION = ["moreover", "furthermore", "in addition to", "coupled with", "alongside"]
EXEMPLIFICATION = ["as illustrated by", "notably", "particularly", "in the context of", "as evidenced in"]

# ==================== CATEGORY 4: NOMINALIZATION ====================
NOMINALIZATION = {
    "analyze": "analysis", "investigate": "investigation", "fail": "failure",
    "apply": "application", "assume": "assumption", "determine": "determination",
    "examine": "examination", "establish": "establishment", "demonstrate": "demonstration",
    "indicate": "indication", "argue": "argument", "suggest": "suggestion",
    "conclude": "conclusion", "observe": "observation", "explain": "explanation",
    "explore": "exploration", "compare": "comparison", "contrast": "contrast",
    "transform": "transformation", "vary": "variation", "develop": "development",
    "conclude": "conclusion", "improve": "improvement", "increase": "increase",
    "decrease": "decrease", "change": "change", "implement": "implementation",
}

# ==================== CATEGORY 5: AI TRAP WORDS ====================
AI_TRAP = ["delve", "tapestry", "testament", "realm", "crucial", "multifaceted", "paradigm",
           "tapestry of", "a testament to", "in the realm of", "delve into",
           "game-changing", "groundbreaking", "pivotal", "revolutionary"]

# ==================== CATEGORY 6: OWN VOICE ====================
OWN_VOICE = ["nuance", "nuanced", "implicit", "explicit", "underpinning", "tenuous",
             "discrepancy", "contextualize", "insofar as", "corroborate", "hence", "context",
             "perspective", "viewpoint", "insight", "observation"]

# ==================== CATEGORY 7: SYNONYMS ====================
SYNONYMS = {
    "important": ["vital", "significant", "substantial", "salient", "notable", "key", "critical"],
    "show": ["demonstrate", "illustrate", "reveal", "indicate", "exhibit", "display"],
    "find": ["discover", "identify", "determine", "ascertain", "uncover"],
    "argue": ["contend", "maintain", "assert", "posit", "propose", "claim"],
    "explain": ["elucidate", "explicate", "clarify", "expound", "illuminate"],
    "change": ["alter", "modify", "transform", "convert", "adapt", "adjust"],
    "increase": ["augment", "amplify", "escalate", "enhance", "intensify", "boost"],
    "decrease": ["diminish", "reduce", "lessen", "curtail", "abate", "lower"],
    "cause": ["engender", "produce", "precipitate", "trigger", "induce", "lead to"],
    "affect": ["influence", "impact", "shape", "mold", "determine", "alter"],
    "use": ["employ", "utilize", "leverage", "apply", "exercise", "harness"],
    "think": ["believe", "consider", "cogitate", "contemplate", "ponder", "reason"],
    "understand": ["comprehend", "apprehend", "grasp", "fathom", "perceive"],
    "consider": ["contemplate", "deliberate", "evaluate", "assess", "weigh", "review"],
    "suggest": ["propose", "recommend", "advocate", "intimate", "imply", "recommend"],
    "prove": ["demonstrate", "establish", "substantiate", "corroborate", "validate"],
    "include": ["encompass", "comprise", "incorporate", "embrace", "involve"],
    "different": ["distinct", "divergent", "disparate", "dissimilar", "contrasting"],
    "similar": ["alike", "analogous", "comparable", "parallel", "homologous"],
    "however": ["nevertheless", "nonetheless", "yet", "though", "albeit"],
    "therefore": ["thus", "hence", "consequently", "accordingly", "ergo"],
    "problem": ["issue", "challenge", "concern", "difficulty", "impediment", "obstacle"],
    "solution": ["resolution", "remedy", "answer", "fix", "workaround", "approach"],
    "result": ["outcome", "consequence", "effect", "finding", "determination"],
    "research": ["study", "investigation", "inquiry", "examination", "analysis"],
    "method": ["approach", "technique", "procedure", "methodology", "strategy"],
    "data": ["information", "figures", "metrics", "statistics", "evidence"],
    "technology": ["tech", "innovation", "advancement", "development", "progress"],
    "result": ["outcome", "finding", "conclusion", "effect", "impact"],
}

# ==================== CATEGORY 8: AI PHRASES TO REMOVE ====================
AI_PHRASES = [
    (r"\bFurthermore\b", "Also"),
    (r"\bMoreover\b", "Plus"),
    (r"\bHowever\b", "Nevertheless"),
    (r"\bTherefore\b", "Thus"),
    (r"\bConsequently\b", "Hence"),
    (r"\bNevertheless\b", "Yet"),
    (r"\bAdditionally\b", "Plus"),
    (r"\bIn conclusion\b", "Overall"),
    (r"\bIn summary\b", "To summarize"),
    (r"\bIt is important to note\b", "Notably"),
    (r"\bIt is worth noting\b", ""),
    (r"\bplays a crucial role\b", "is important"),
    (r"\bplays a vital role\b", "matters"),
    (r"\bhas revolutionized\b", "has changed"),
    (r"\bhas the potential to\b", "can"),
    (r"\bin recent years\b", "Recently"),
    (r"\bFirst and foremost\b", "Primarily"),
    (r"\bLast but not least\b", "Finally"),
    (r"\bOn the other hand\b", "Conversely"),
    (r"\bWith regard to\b", "Regarding"),
    (r"\bIn terms of\b", "For"),
    (r"\bAs a matter of fact\b", "In fact"),
    (r"\bIt goes without saying\b", ""),
    (r"\bNeedless to say\b", ""),
    (r"\bIn general\b", "Generally"),
    (r"\bAs a result\b", "Thus"),
    (r"\bFor example\b", "For instance"),
    (r"\bessentially\b", "basically"),
    (r"\btypically\b", "usually"),
    (r"\bparticularly\b", "especially"),
    (r"\bimportantly\b", ""),
    (r"\bsignificantly\b", "greatly"),
    (r"\bapproximately\b", "about"),
    (r"\bregarding\b", "about"),
    (r"\bdespite\b", "even with"),
    (r"\balthough\b", "even though"),
    (r"\bIt can be concluded that\b", "This shows"),
    (r"\bThe findings suggest that\b", "Findings indicate"),
    (r"\bresearch has shown that\b", "studies show"),
]

# ==================== INTRO FRAMEWORKS ====================
INTRO_FRAMEWORKS = [
    "This study examines...",
    "The present research investigates...",
    "A central concern of this analysis is...",
    "This inquiry proceeds from the premise that...",
    "The following discussion addresses...",
    "This paper argues that...",
    "It is the contention of this study that...",
    "The central claim advanced here is that...",
]

# ==================== FUNCTIONS ====================

def remove_ai_patterns(text: str) -> str:
    for pattern, replacement in AI_PHRASES:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text


def remove_ai_trap_words(text: str) -> str:
    for phrase in AI_TRAP:
        text = re.sub(r'\b' + re.escape(phrase) + r'\b', "", text, flags=re.IGNORECASE)
    return text


def apply_nominalization(text: str) -> str:
    for verb, noun in NOMINALIZATION.items():
        pattern = r'\b' + verb + r'(ed|s|ing)?\b'
        if random.random() < 0.25:
            text = re.sub(pattern, noun, text, flags=re.IGNORECASE)
    return text


def add_stance_markers(text: str) -> str:
    sentences = re.split(r'(?<=[.!?])\s+', text)
    result = []
    for sent in sentences:
        if random.random() < 0.15 and len(sent.split()) > 8:
            marker = random.choice(HEDGING + BOOSTING)
            sent = f"{marker.capitalize()}, {sent[0].lower()}{sent[1:]}"
        result.append(sent)
    return ' '.join(result)


def add_reporting_verbs(text: str) -> str:
    if random.random() < 0.2:
        verb = random.choice(NEUTRAL_REPORTING + INTERPRETIVE)
        text += f" This study {verb} that"
    return text


def add_connectors(text: str) -> str:
    if random.random() < 0.2:
        connector = random.choice(CAUSATION + ADDITION)
        text += f", {connector},"
    return text


def add_own_voice(text: str) -> str:
    sentences = re.split(r'(?<=[.!?])\s+', text)
    if len(sentences) > 2 and random.random() < 0.3:
        pos = random.randint(1, len(sentences) - 1)
        voice_word = random.choice(OWN_VOICE)
        sentences.insert(pos, voice_word)
    return ' '.join(sentences)


def replace_synonyms(text: str) -> str:
    words = text.split()
    result = []
    for word in words:
        clean = word.lower().strip('.,!?;:"()[]{}')
        if clean in SYNONYMS and random.random() > 0.5:
            replacement = random.choice(SYNONYMS[clean])
            if word[0].isupper():
                replacement = replacement.capitalize()
            result.append(replacement)
        else:
            result.append(word)
    return ' '.join(result)


def vary_sentence_structure(text: str) -> str:
    sentences = re.split(r'(?<=[.!?])\s+', text)
    result = []
    for i, sent in enumerate(sentences):
        words = sent.split()
        
        # Split long sentences
        if len(words) > 22 and '.' in sent:
            parts = sent.split('. ', 1)
            if len(parts) > 1 and len(parts[0].split()) > 10:
                result.append(parts[0] + '.')
                result.append(parts[1].strip().capitalize())
                continue
        
        # Combine short sentences
        if len(words) < 7 and i + 1 < len(sentences):
            next_words = sentences[i + 1].split()
            if len(next_words) < 12:
                combined = sent.rstrip('.') + '; ' + sentences[i + 1].lower()
                result.append(combined)
                continue
        
        # Randomly add framework
        if random.random() < 0.15 and len(words) > 10:
            framework = random.choice(INTRO_FRAMEWORKS)
            sent = sent[:1].lower() + sent[1:]
        
        result.append(sent)
    return ' '.join(result)


def add_contractions(text: str) -> str:
    contractions = [
        (r"\bcannot\b", "can't"),
        (r"\bwill not\b", "won't"),
        (r"\bdo not\b", "don't"),
        (r"\bdoes not\b", "doesn't"),
        (r"\bdid not\b", "didn't"),
        (r"\bis not\b", "isn't"),
        (r"\bare not\b", "aren't"),
        (r"\bwas not\b", "wasn't"),
        (r"\bshould not\b", "shouldn't"),
        (r"\bcould not\b", "couldn't"),
        (r"\bit is\b", "it's"),
        (r"\bwe are\b", "we're"),
        (r"\bthey are\b", "they're"),
        (r"\bI am\b", "I'm"),
        (r"\bthat is\b", "that's"),
    ]
    
    for pattern, replacement in contractions:
        if random.random() < 0.4:
            text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text


def clean_text(text: str) -> str:
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\.\s*\.', '.', text)
    text = re.sub(r',\s*,', ',', text)
    text = re.sub(r'\s+\.', '.', text)
    text = text.strip()
    if text and text[-1] not in '.!?':
        text += '.'
    return text


def humanize_unified(text: str, passes: int = 2) -> str:
    """
    Unified humanizer - combines all techniques
    """
    for _ in range(passes):
        # Step 1: Remove AI patterns and phrases
        text = remove_ai_patterns(text)
        text = remove_ai_trap_words(text)
        
        # Step 2: Replace synonyms
        text = replace_synonyms(text)
        
        # Step 3: Apply nominalization
        text = apply_nominalization(text)
        
        # Step 4: Vary sentence structure
        sentences = re.split(r'(?<=[.!?])\s+', text)
        text = vary_sentence_structure(' '.join(sentences))
        
        # Step 5: Add style elements
        text = add_stance_markers(text)
        text = add_reporting_verbs(text)
        text = add_connectors(text)
        text = add_own_voice(text)
        
        # Step 6: Add contractions
        text = add_contractions(text)
        
        # Step 7: Clean up
        text = clean_text(text)
    
    return text


# ==================== MAIN ====================
if __name__ == "__main__":
    test = """Modern plagiarism and AI detectors don't just look for identical words; they analyze stylistic fingerprints. Simply swapping synonyms will not get you below 10%. Your project must focus on structural transformation. Furthermore, this represents a crucial paradigm shift in the field. However, it is important to note that more research is needed. Consequently, we recommend further study."""
    
    result = humanize_unified(test, passes=2)
    print("="*70)
    print("ORIGINAL:")
    print("="*70)
    print(test)
    print("\n" + "="*70)
    print("HUMANIZED (UNIFIED):")
    print("="*70)
    print(result)