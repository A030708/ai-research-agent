import re
import random
from typing import List, Dict


# CATEGORY 1: STANCE AND MODALITY MARKERS
HEDGING = ["suggests", "indicates", "appears", "tends", "implies", "potentially", "presumably"]
BOOSTING = ["demonstrates", "establishes", "confirms", "validates", "underscores", "unequivocally"]
CONTRAST = ["conversely", "nevertheless", "albeit", "notwithstanding", "in contrast to", "diverging from"]

# CATEGORY 2: REPORTING VERBS
NEUTRAL_REPORTING = ["notes", "observes", "states", "comments", "remarks"]
INTERPRETIVE = ["posits", "theorizes", "hypothesizes", "postulates", "contends"]
CRITICAL = ["challenges", "refutes", "disputes", "questions", "problematizes"]

# CATEGORY 3: LOGICAL CONNECTORS
CAUSATION = ["thereby", "thus", "consequently", "stemming from", "attributable to"]
ADDITION = ["moreover", "furthermore", "in addition to", "coupled with", "alongside"]
EXEMPLIFICATION = ["as illustrated by", "notably", "particularly", "in the context of", "as evidenced in"]

# CATEGORY 4: NOMINALIZATION
NOMINALIZATION = {
    "analyze": "analysis", "investigate": "investigation", "fail": "failure",
    "apply": "application", "assume": "assumption", "determine": "determination",
    "examine": "examination", "establish": "establishment", "demonstrate": "demonstration",
    "indicate": "indication", "argue": "argument", "suggest": "suggestion",
    "conclude": "conclusion", "observe": "observation", "explain": "explanation",
    "explore": "exploration", "compare": "comparison", "contrast": "contrast",
    "transform": "transformation", "vary": "variation", "develop": "development",
}

# CATEGORY 5: AI TRAP WORDS (TO AVOID)
AI_TRAP = ["delve", "tapestry", "testament", "realm", "crucial", "multifaceted", "paradigm", 
           "tapestry of", "a testament to", "in the realm of", "delve into"]

# CATEGORY 6: OWN VOICE WORDS
OWN_VOICE = ["nuance", "nuanced", "implicit", "explicit", "underpinning", "tenuous", 
             "discrepancy", "contextualize", "insofar as", "corroborate", "hence", "context"]

# CATEGORY 7: COMMON ACADEMIC SYNONYMS
SYNONYMS = {
    "important": ["vital", "significant", "substantial", "salient", "notable"],
    "show": ["demonstrate", "illustrate", "reveal", "indicate", "exhibit"],
    "find": ["discover", "identify", "determine", "ascertain", "uncover"],
    "argue": ["contend", "maintain", "assert", "posit", "propose"],
    "explain": ["elucidate", "explicate", "clarify", "expound", "illuminate"],
    "change": ["alter", "modify", "transform", "convert", "adapt"],
    "increase": ["augment", "amplify", "escalate", "enhance", "intensify"],
    "decrease": ["diminish", "reduce", "lessen", "curtail", "abate"],
    "cause": ["engender", "produce", "precipitate", "trigger", "induce"],
    "affect": ["influence", "impact", "shape", "mold", "determine"],
    "use": ["employ", "utilize", "leverage", "apply", "exercise"],
    "think": ["believe", "consider", "cogitate", "contemplate", "ponder"],
    "understand": ["comprehend", "apprehend", "grasp", "fathom", "perceive"],
    "consider": ["contemplate", "deliberate", "evaluate", "assess", "weigh"],
    "suggest": ["propose", "recommend", "advocate", "intimate", "imply"],
    "prove": ["demonstrate", "establish", "substantiate", "corroborate", "validate"],
    "include": ["encompass", "comprise", "incorporate", "embrace", "involve"],
    "different": ["distinct", "divergent", "disparate", "dissimilar", "contrasting"],
    "similar": ["alike", "analogous", "comparable", "parallel", "homologous"],
    "however": ["nevertheless", "nonetheless", "yet", "though", "albeit"],
    "therefore": ["thus", "hence", "consequently", "accordingly", "ergo"],
    "example": ["instance", "case", "illustration", "exemplar", "specimen"],
    "aspect": ["facet", "dimension", "element", "component", "factor"],
    "problem": ["issue", "challenge", "concern", "difficulty", "impediment"],
    "solution": ["resolution", "remedy", "answer", "fix", "workaround"],
    "result": ["outcome", "consequence", "effect", "finding", "determination"],
}

# AI PHRASES TO REMOVE
AI_PHRASES = [
    (r"\bFurthermore\b", "Additionally"),
    (r"\bMoreover\b", "Also"),
    (r"\bHowever\b", "Nevertheless"),
    (r"\bTherefore\b", "Thus"),
    (r"\bConsequently\b", "Hence"),
    (r"\bNevertheless\b", "Yet"),
    (r"\bAdditionally\b", "Plus"),
    (r"\bIn conclusion\b", "Overall"),
    (r"\bIn summary\b", "To summarize"),
    (r"\bIt is important to note\b", "Notably"),
    (r"\bIt is worth noting\b", ""),
    (r"\bplays a crucial role\b", "is significant"),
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
    (r"\bparticulary\b", "especially"),
]

# INTRODUCTORY FRAMEWORKS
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

# TRANSITIONAL PHRASES
TRANSITIONS = [
    "Having established this point,",
    "This leads naturally to the question of...",
    "A corollary of this observation is...",
    "This invites further examination of...",
    "Turning now to the issue of...",
    "This brings us to a consideration of...",
    "An implication that follows is...",
    "A notable exception is...",
    "This point is borne out by...",
    "Corroborating evidence comes from...",
]

# CONCLUDING PHRASES
CONCLUSIONS = [
    "In summation,",
    "To recapitulate,",
    "The foregoing analysis demonstrates...",
    "This study contributes by...",
    "The findings suggest that...",
    "The broader significance lies in...",
    "These results indicate that...",
    "Ultimately,",
    "In the final analysis,",
    "Taking everything into account,",
]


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
        if random.random() < 0.3:
            text = re.sub(pattern, noun, text, flags=re.IGNORECASE)
    return text


def add_stance_markers(text: str) -> str:
    sentences = re.split(r'(?<=[.!?])\s+', text)
    result = []
    for sent in sentences:
        if random.random() < 0.2 and len(sent.split()) > 10:
            marker = random.choice(HEDGING + BOOSTING)
            sent = f"{marker.capitalize()}, {sent[0].lower()}{sent[1:]}"
        result.append(sent)
    return ' '.join(result)


def add_reporting_verbs(text: str) -> str:
    if random.random() < 0.3:
        verb = random.choice(NEUTRAL_REPORTING + INTERPRETIVE)
        text += f" This study {verb} that"
    return text


def add_connectors(text: str) -> str:
    if random.random() < 0.25:
        connector = random.choice(CAUSATION + ADDITION)
        text += f", {connector},"
    return text


def add_own_voice(text: str) -> str:
    sentences = re.split(r'(?<=[.!?])\s+', text)
    if len(sentences) > 2:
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
        
        if len(words) > 20 and '.' in sent:
            parts = sent.split('. ', 1)
            if len(parts) > 1:
                result.append(parts[0] + '.')
                result.append(parts[1].strip().capitalize())
                continue
        
        if len(words) < 6 and i + 1 < len(sentences):
            next_words = sentences[i + 1].split()
            if len(next_words) < 10:
                combined = sent.rstrip('.') + '; ' + sentences[i + 1].lower()
                result.append(combined)
                continue
        
        if random.random() < 0.2 and len(words) > 8:
            framework = random.choice(INTRO_FRAMEWORKS)
            sent = sent[:1].lower() + sent[1:]
        
        result.append(sent)
    return ' '.join(result)


def clean_text(text: str) -> str:
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\.\s*\.', '.', text)
    text = re.sub(r',\s*,', ',', text)
    text = re.sub(r'\s+\.', '.', text)
    text = text.strip()
    if text and text[-1] not in '.!?':
        text += '.'
    return text


def humanize_research_paper(text: str, passes: int = 3) -> str:
    for _ in range(passes):
        text = remove_ai_patterns(text)
        text = remove_ai_trap_words(text)
        text = replace_synonyms(text)
        text = apply_nominalization(text)
        
        sentences = re.split(r'(?<=[.!?])\s+', text)
        sentences = vary_sentence_structure(' '.join(sentences)).split()
        text = ' '.join(sentences)
        
        text = add_stance_markers(text)
        text = add_reporting_verbs(text)
        text = add_connectors(text)
        text = add_own_voice(text)
        
        text = clean_text(text)
    
    return text


if __name__ == "__main__":
    test = """Modern plagiarism and AI detectors don't just look for identical words; they analyze stylistic fingerprints. Simply swapping synonyms will not get you below 10%. Your project must focus on structural transformation. This is a crucial paradigm that represents a testament to the tapestry of modern academic writing."""
    
    result = humanize_research_paper(test, passes=2)
    print("Original:", test)
    print("\nHumanized:", result)