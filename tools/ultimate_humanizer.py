import re
import random
from typing import List


SYNONYMS = {
    "important": ["vital", "crucial", "key", "significant", "essential"],
    "modern": ["contemporary", "current", "present-day", "today's"],
    "help": ["assist", "support", "aid", "enable"],
    "use": ["utilize", "employ", "apply", "leverage"],
    "common": ["widespread", "frequent", "typical", "regular"],
    "different": ["various", "diverse", "distinct", "multiple"],
    "problem": ["issue", "challenge", "concern", "difficulty"],
    "solution": ["answer", "fix", "resolution", "remedy"],
    "process": ["procedure", "method", "workflow", "system"],
    "result": ["outcome", "effect", "consequence", "finding"],
    "show": ["demonstrate", "illustrate", "reveal", "display"],
    "find": ["discover", "locate", "identify", "determine"],
    "think": ["believe", "consider", "argue", "suggest"],
    "work": ["function", "operate", "run", "perform"],
    "way": ["method", "approach", "technique", "strategy"],
    "make": ["create", "develop", "produce", "generate"],
    "give": ["provide", "offer", "supply", "grant"],
    "get": ["obtain", "acquire", "receive", "secure"],
    "also": ["plus", "additionally", "furthermore", "as well"],
    "but": ["however", "yet", "nevertheless", "still"],
    "because": ["since", "as", "due to", "owing to"],
    "so": ["therefore", "thus", "consequently", "hence"],
    "like": ["such as", "for example", "for instance"],
    "many": ["numerous", "substantial", "significant", "various"],
    "can": ["could", "may", "might", "are able to"],
    "must": ["should", "need to", "have to", "ought to"],
    "will": ["shall", "is going to", "will"],
}


AI_PHRASES = [
    (r"\bFurthermore\b", "Also"),
    (r"\bMoreover\b", "Plus"),
    (r"\bHowever\b", "But"),
    (r"\bTherefore\b", "So"),
    (r"\bConsequently\b", "So"),
    (r"\bNevertheless\b", "But"),
    (r"\bAdditionally\b", "Also"),
    (r"\bThus\b", "So"),
    (r"\bHence\b", "So"),
    (r"\bIn conclusion\b", "Finally"),
    (r"\bIn summary\b", "Overall"),
    (r"\bIt is important to note\b", ""),
    (r"\bIt is worth noting\b", ""),
    (r"\bplays a crucial role\b", "matters"),
    (r"\bplays a vital role\b", "is important"),
    (r"\bcannot be ignored\b", "matters"),
    (r"\bhas revolutionized\b", "has changed"),
    (r"\bhas the potential to\b", "can"),
    (r"\bin recent years\b", "Lately"),
    (r"\bCurrently\b", "Now"),
    (r"\bFirst and foremost\b", "Mainly"),
    (r"\bLast but not least\b", "Also"),
    (r"\bAll things considered\b", "Basically"),
    (r"\bOn the other hand\b", "But"),
    (r"\bwith regard to\b", "about"),
    (r"\bin terms of\b", "for"),
    (r"\bAs a matter of fact\b", "Actually"),
    (r"\bIt goes without saying\b", ""),
    (r"\bNeedless to say\b", ""),
    (r"\bIn general\b", "Generally"),
    (r"\bAs a result\b", "So"),
    (r"\bFor example\b", "Like"),
    (r"\bessentially\b", "basically"),
    (r"\btypically\b", "usually"),
    (r"\bparticularly\b", "especially"),
    (r"\bsignificantly\b", "greatly"),
]


INTRO_PHRASES = [
    "In practice,",
    "From a practical standpoint,",
    "When you look at it this way,",
    "The thing is,",
    "Here's what I mean:",
    "To put it simply,",
    "The core point is,",
    "What matters most is,",
    "Essentially,",
    "Actually,",
]


def split_sentences(text):
    return re.split(r'(?<=[.!?])\s+', text)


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


def remove_ai_phrases(text):
    for pattern, replacement in AI_PHRASES:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text


def vary_sentences(sentences):
    result = []
    for i, sent in enumerate(sentences):
        words = sent.split()
        
        if len(words) > 20 and '.' in sent:
            parts = sent.split('. ', 1)
            if len(parts) > 1 and len(parts[0].split()) > 10:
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
            intro = random.choice(INTRO_PHRASES)
            sent = intro + " " + sent[0].lower() + sent[1:]
        
        result.append(sent)
    return result


def clean(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\.\s*\.', '.', text)
    text = re.sub(r',\s*,', ',', text)
    text = text.strip()
    if text and text[-1] not in '.!?':
        text += '.'
    return text


def ultimate_humanize(text, passes=3):
    for _ in range(passes):
        text = remove_ai_phrases(text)
        text = replace_synonyms(text)
        sentences = split_sentences(text)
        sentences = vary_sentences(sentences)
        text = ' '.join(sentences)
        text = clean(text)
    return text


if __name__ == "__main__":
    test = """Modern plagiarism and AI detectors don't just look for identical words; they analyze stylistic fingerprints. Simply swapping synonyms will not get you below 10%. Your project must focus on structural transformation. Free tools include Duplichecker, NeuralWriter, and QuillBot. These tools help reduce plagiarism. However, no guarantee exists for 100% bypass."""
    
    result = ultimate_humanize(test, passes=3)
    print("Original:", test)
    print("\nHumanized:", result)