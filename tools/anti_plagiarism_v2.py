import re
import random
from typing import List, Tuple


SYNYMS = {
    "important": ["crucial", "significant", "vital", "essential", "key"],
    "modern": ["contemporary", "current", "present-day", "today's"],
    "help": ["assist", "support", "aid", "enable"],
    "use": ["utilize", "employ", "apply", "leverage"],
    "common": ["widespread", "frequent", "typical", "regular"],
    "different": ["various", "diverse", "distinct", "multiple"],
    "several": ["numerous", "multiple", "many", "various"],
    "basic": ["fundamental", "core", "essential", "primary"],
    "result": ["outcome", "effect", "consequence", "findings"],
    "problem": ["issue", "challenge", "concern", "difficulty"],
    "solution": ["answer", "fix", "resolution", "remedy"],
    "way": ["method", "approach", "technique", "strategy"],
    "process": ["procedure", "method", "workflow", "system"],
    "need": ["require", "demand", "necessitate"],
    "make": ["create", "develop", "produce", "generate"],
    "good": ["effective", "beneficial", "advantageous", "valuable"],
    "bad": ["problematic", "unfavorable", "detrimental", "harmful"],
    "big": ["substantial", "significant", "major", "large"],
    "small": ["minimal", "limited", "minor", "compact"],
    "get": ["obtain", "acquire", "receive", "secure"],
    "show": ["demonstrate", "illustrate", "reveal", "display"],
    "find": ["discover", "locate", "identify", "determine"],
    "think": ["believe", "consider", "argue", "suggest"],
    "know": ["understand", "recognize", "comprehend"],
    "want": ["desire", "seek", "aim", "prefer"],
    "like": ["prefer", "enjoy", "appreciate", "favor"],
    "give": ["provide", "offer", "supply", "grant"],
    "take": ["obtain", "acquire", "extract", "remove"],
    "come": ["arrive", "reach", "appear", "approach"],
    "see": ["observe", "notice", "view", "witness"],
    "look": ["examine", "inspect", "review", "check"],
    "seem": ["appear", "feel", "sound", "look"],
    "say": ["state", "mention", "explain", "describe"],
    "tell": ["inform", "notify", "advise", "brief"],
    "ask": ["inquire", "question", "query", "probe"],
    "work": ["function", "operate", "run", "perform"],
    "write": ["compose", "draft", "author", "create"],
    "part": ["component", "element", "section", "segment"],
    "kind": ["type", "sort", "category", "class"],
    "lot": ["many", "numerous", "substantial"],
    "actually": ["in fact", "truly", "really", "genuinely"],
    "basically": ["fundamentally", "essentially", "primarily"],
    "usually": ["typically", "generally", "ordinarily"],
    "really": ["truly", "genuinely", "certainly", "definitely"],
    "maybe": ["perhaps", "possibly", "potentially"],
    "something": ["a thing", "an aspect", "an element"],
    "things": ["aspects", "elements", "factors", "items"],
    "because": ["since", "as", "due to", "owing to"],
    "also": ["additionally", "furthermore", "moreover", "plus"],
    "but": ["however", "yet", "nevertheless", "still"],
    "or": ["alternatively", "otherwise", "or else"],
    "so": ["therefore", "thus", "consequently", "hence"],
    "if": ["should", "provided that", "in case", "assuming"],
    "when": ["whenever", "as soon as", "once", "after"],
    "then": ["afterward", "subsequently", "later", "next"],
    "than": ["compared to", "rather than", "as opposed to"],
    "must": ["should", "need to", "have to", "ought to"],
    "can": ["could", "may", "might", "are able to"],
    "will": ["will", "is going to", "shall"],
}


PHRASE_REPLACEMENTS = [
    ("In today's", "At present"),
    ("On the other hand", "Conversely"),
    ("For example", "For instance"),
    ("In other words", "To clarify"),
    ("As a result", "Consequently"),
    ("In conclusion", "Ultimately"),
    ("It is important to note", "Notably"),
    ("Due to the fact that", "Because"),
    ("At the same time", "Simultaneously"),
    ("In addition", "Furthermore"),
    ("With regard to", "Regarding"),
    ("In spite of", "Despite"),
    ("First of all", "Initially"),
    ("Moreover", "Additionally"),
    ("Nevertheless", "However"),
    ("In fact", "Actually"),
    ("It is worth noting", "Notably"),
]


INTRODUCTORY_PHRASES = [
    "From a practical standpoint,",
    "From an academic perspective,",
    "In practice,",
    "In the real world,",
    "When applying this to real scenarios,",
    "This approach proves effective when",
    "It is worth noting that",
    "An important aspect to consider is that",
    "Essentially,",
    "In essence,",
    "To put it simply,",
    "Looking at it from a practical angle,",
    "One key point is that",
    "A fundamental truth is that",
    "The core idea is that",
]


def split_sentences(text: str) -> List[str]:
    text = re.sub(r'([.!?])\s+', r'\1|', text)
    sentences = [s.strip() for s in text.split('|') if s.strip()]
    return sentences


def clean_text(text: str) -> str:
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\.\.+', '.', text)
    text = re.sub(r'\s+\.', '.', text)
    text = re.sub(r'\s+,', ',', text)
    text = text.strip()
    if text and not text[-1] in '.!?':
        text += '.'
    return text


def replace_synonyms(text: str) -> str:
    words = text.split()
    new_words = []
    for word in words:
        lower = word.lower().strip('.,!?;:"()[]')
        if lower in SYNYMS:
            replacement = random.choice(SYNYMS[lower])
            if word[0].isupper():
                replacement = replacement.capitalize()
            new_words.append(replacement)
        else:
            new_words.append(word)
    return ' '.join(new_words)


def replace_phrases(text: str) -> str:
    for old, new in PHRASE_REPLACEMENTS:
        text = re.sub(r'\b' + re.escape(old) + r'\b', new, text, flags=re.IGNORECASE)
    return text


def add_intro_phrase(sentence: str) -> str:
    if random.random() < 0.3 and len(sentence.split()) > 10:
        intro = random.choice(INTRODUCTORY_PHRASES)
        sentence = intro + " " + sentence[0].lower() + sentence[1:]
    return sentence


def vary_sentence_length(sentences: List[str]) -> List[str]:
    result = []
    for i, sent in enumerate(sentences):
        words = sent.split()
        if len(words) > 25 and '.' in sent:
            parts = sent.split('. ', 1)
            if len(parts) > 1 and len(parts[0].split()) > 8:
                result.append(parts[0] + '.')
                result.append(parts[1].strip().capitalize())
                continue
        if len(words) < 6 and i + 1 < len(sentences):
            next_sent = sentences[i + 1]
            if len(next_sent.split()) < 10:
                combined = sent.rstrip('. ') + '; ' + next_sent.lower()
                result.append(combined)
                continue
        result.append(sent)
    return result


def restructure_paragraph(text: str) -> str:
    sentences = split_sentences(text)
    random.shuffle(sentences)
    return ' '.join(sentences)


def add_examples(text: str) -> str:
    additions = [
        " This can be observed in real-world applications.",
        " Consider how this applies in practical scenarios.",
        " In practice, this translates to tangible benefits.",
        " This is particularly evident in contemporary settings.",
        " Such approaches are becoming increasingly common.",
    ]
    sentences = split_sentences(text)
    if len(sentences) > 2:
        text += random.choice(additions)
    return text


def full_humanize(text: str) -> str:
    text = replace_phrases(text)
    sentences = split_sentences(text)
    new_sentences = []
    for sent in sentences:
        sent = replace_synonyms(sent)
        sent = add_intro_phrase(sent)
        new_sentences.append(sent)
    new_sentences = vary_sentence_length(new_sentences)
    text = ' '.join(new_sentences)
    text = add_examples(text)
    text = clean_text(text)
    return text


if __name__ == "__main__":
    test_text = """Modern plagiarism and AI detectors don't just look for identical words; they analyze stylistic fingerprints. Simply swapping synonyms will not get you below 10%. Your project must focus on structural transformation."""
    result = full_humanize(test_text)
    print("Original:", test_text)
    print("Humanized:", result)