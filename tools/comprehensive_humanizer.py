import re
import random


CATEGORY1_STANCE = {
    "hedging": ["suggests", "indicates", "appears", "tends", "implies", "potentially", "presumably"],
    "boosting": ["demonstrates", "establishes", "confirms", "validates", "underscores", "unequivocally"],
    "contrast": ["conversely", "nevertheless", "albeit", "notwithstanding", "in contrast to", "diverging from"],
}

CATEGORY2_REPORTING = {
    "neutral": ["notes", "observes", "states", "comments", "remarks"],
    "interpretive": ["posits", "theorizes", "hypothesizes", "postulates", "contends"],
    "critical": ["challenges", "refutes", "disputes", "questions", "problematizes"],
}

CATEGORY3_CONNECTORS = {
    "causation": ["thereby", "thus", "consequently", "stemming from", "attributable to"],
    "addition": ["moreover", "furthermore", "in addition to", "coupled with", "alongside"],
    "exemplification": ["as illustrated by", "notably", "particularly", "in the context of", "as evidenced in"],
}

CATEGORY4_NOMINALIZATION = {
    "analyze": "analysis",
    "investigate": "investigation",
    "fail": "failure",
    "apply": "application",
    "assume": "assumption",
    "determine": "determination",
    "examine": "examination",
    "establish": "establishment",
    "demonstrate": "demonstration",
    "indicate": "indication",
}

AI_TRAP_WORDS = ["delve", "tapestry", "testament", "realm", "crucial", "multifaceted", "paradigm"]

OWN_VOICE_WORDS = ["nuance", "nuanced", "implicit", "explicit", "underpinning", "tenuous", "discrepancy", "contextualize", "ubiquitous", "insofar as", "corroborate", "hence"]

SYNONYMS = {
    "important": ["vital", "crucial", "key", "significant", "essential"],
    "modern": ["contemporary", "current", "present-day"],
    "help": ["assist", "support", "aid", "enable"],
    "use": ["utilize", "employ", "apply", "leverage"],
    "problem": ["issue", "challenge", "concern", "difficulty"],
    "solution": ["answer", "fix", "resolution"],
    "result": ["outcome", "effect", "consequence"],
    "show": ["demonstrate", "illustrate", "reveal"],
    "find": ["discover", "identify", "determine"],
    "think": ["believe", "consider", "argue"],
    "work": ["function", "operate", "run"],
    "way": ["method", "approach", "technique"],
    "also": ["plus", "additionally", "furthermore"],
    "but": ["however", "yet", "nevertheless"],
    "because": ["since", "as", "due to"],
    "so": ["therefore", "thus", "hence"],
    "like": ["such as", "for example"],
    "many": ["numerous", "substantial", "various"],
    "can": ["could", "may", "might"],
    "must": ["should", "need to", "ought to"],
}

AI_PHRASES = [
    (r"\bFurthermore\b", "Also"),
    (r"\bMoreover\b", "Plus"),
    (r"\bHowever\b", "But"),
    (r"\bTherefore\b", "Thus"),
    (r"\bConsequently\b", "So"),
    (r"\bNevertheless\b", "Yet"),
    (r"\bAdditionally\b", "Plus"),
    (r"\bIn conclusion\b", "Ultimately"),
    (r"\bIn summary\b", "Overall"),
    (r"\bIt is important to note\b", ""),
    (r"\bplays a crucial role\b", "matters"),
    (r"\bhas revolutionized\b", "has changed"),
    (r"\bin recent years\b", "Lately"),
    (r"\bFirst and foremost\b", "Mainly"),
    (r"\bLast but not least\b", "Also"),
    (r"\bOn the other hand\b", "Conversely"),
]

INTRO_PHRASES = [
    "In practice,",
    "From a practical standpoint,",
    "When examining this,",
    "The core point is,",
    "What matters is,",
    "Essentially,",
    "To put it simply,",
    "A key consideration is that",
    "This analysis proceeds from the premise that",
    "The central argument rests on",
]


def remove_ai_phrases(text):
    for pattern, replacement in AI_PHRASES:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text


def remove_ai_trap_words(text):
    for word in AI_TRAP_WORDS:
        text = re.sub(r'\b' + word + r'\b', "", text, flags=re.IGNORECASE)
    return text


def add_own_voice_word(text):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    if len(sentences) > 2:
        pos = random.randint(1, len(sentences) - 1)
        sentences.insert(pos, random.choice(OWN_VOICE_WORDS))
        text = ' '.join(sentences)
    return text


def use_nominalization(text):
    for verb, noun in CATEGORY4_NOMINALIZATION.items():
        pattern = r'\bThe ' + verb + r'(ed|s)?\b'
        replacement = f"The {noun}"
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text


def vary_stance(text):
    for category, words in CATEGORY1_STANCE.items():
        if random.random() < 0.3:
            text += f" This {random.choice(words)} the argument."
    return text


def vary_reporting(text):
    for category, words in CATEGORY2_REPORTING.items():
        if random.random() < 0.3:
            text += f" The author {random.choice(words)} that"
    return text


def vary_connectors(text):
    for category, words in CATEGORY3_CONNECTORS.items():
        if random.random() < 0.3:
            text += f", {random.choice(words)},"
    return text


def replace_synonyms(text):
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


def vary_sentence_structure(sentences):
    result = []
    for i, sent in enumerate(sentences):
        words = sent.split()
        
        if len(words) > 25 and '.' in sent:
            parts = sent.split('. ', 1)
            if len(parts) > 1:
                result.append(parts[0] + '.')
                result.append(parts[1].strip().capitalize())
                continue
        
        if len(words) < 6 and i + 1 < len(sentences):
            next_words = sentences[i + 1].split()
            if len(next_words) < 12:
                combined = sent.rstrip('.') + '; ' + sentences[i + 1].lower()
                result.append(combined)
                continue
        
        if random.random() < 0.2 and len(words) > 8:
            intro = random.choice(INTRO_PHRASES)
            sent = intro + " " + sent[0].lower() + sent[1:]
        
        result.append(sent)
    return result


def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\.\s*\.', '.', text)
    text = re.sub(r',\s*,', ',', text)
    text = re.sub(r'\s+\.', '.', text)
    text = text.strip()
    if text and text[-1] not in '.!?':
        text += '.'
    return text


def comprehensive_humanize(text, passes=3):
    for _ in range(passes):
        text = remove_ai_phrases(text)
        text = remove_ai_trap_words(text)
        text = replace_synonyms(text)
        
        sentences = re.split(r'(?<=[.!?])\s+', text)
        sentences = vary_sentence_structure(sentences)
        text = ' '.join(sentences)
        
        text = use_nominalization(text)
        text = add_own_voice_word(text)
        
        text = clean_text(text)
    
    return text


if __name__ == "__main__":
    test = """Modern plagiarism and AI detectors don't just look for identical words; they analyze stylistic fingerprints. Simply swapping synonyms will not get you below 10%. Your project must focus on structural transformation. Crucially, delving into the tapestry of language reveals the paradigm of modern writing."""
    
    result = comprehensive_humanize(test, passes=2)
    print("Original:", test)
    print("\nHumanized:", result)