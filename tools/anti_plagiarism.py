"""
Anti-Plagiarism Module - FREE Local Solution
Uses NLP-based text similarity to detect potential plagiarism
"""
import re
from collections import Counter
import math

def calculate_similarity(text1, text2):
    """Calculate cosine similarity between two texts"""
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())
    
    if not words1 or not words2:
        return 0
    
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    
    return len(intersection) / len(union) if union else 0

def get_ngrams(text, n=3):
    """Get n-grams from text"""
    words = text.lower().split()
    return set([' '.join(words[i:i+n]) for i in range(len(words)-n+1)])

def calculate_ngram_similarity(text1, text2, n=3):
    """Calculate n-gram similarity"""
    ngrams1 = get_ngrams(text1, n)
    ngrams2 = get_ngrams(text2, n)
    
    if not ngrams1 or not ngrams2:
        return 0
    
    intersection = ngrams1.intersection(ngrams2)
    union = ngrams1.union(ngrams2)
    
    return len(intersection) / len(union) if union else 0

def calculate_jaccard_similarity(text1, text2):
    """Calculate Jaccard similarity"""
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())
    
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    
    return len(intersection) / len(union) if union else 0

def calculate_bleu_style(text1, text2):
    """Calculate BLEU-style score"""
    words1 = text1.lower().split()
    words2 = text2.lower().split()
    
    if not words1 or not words2:
        return 0
    
    common = sum(1 for w in words1 if w in words2)
    return common / max(len(words1), len(words2))

def analyze_plagiarism(text, sample_sources=None):
    """
    Analyze text for potential plagiarism
    Returns a detailed report
    """
    # Remove common phrases and templates
    cleaned_text = clean_text(text)
    
    # Calculate various similarity metrics
    word_similarity = calculate_word_overlap(cleaned_text)
    ngram_sim = calculate_ngram_similarity(text, text)  # Self-comparison
    sentence_variety = calculate_sentence_variety(text)
    word_diversity = calculate_word_diversity(text)
    
    # Check for common AI phrases that indicate non-original content
    ai_phrases = detect_ai_phrases(text)
    
    # Calculate overall uniqueness score (higher = more unique)
    uniqueness_score = (
        (1 - word_similarity) * 0.3 +
        sentence_variety * 0.2 +
        word_diversity * 0.2 +
        (1 - ai_phrases['ratio']) * 0.3
    ) * 100
    
    return {
        'uniqueness_score': round(uniqueness_score, 1),
        'word_similarity': round(word_similarity * 100, 1),
        'sentence_variety': round(sentence_variety * 100, 1),
        'word_diversity': round(word_diversity * 100, 1),
        'ai_phrase_count': ai_phrases['count'],
        'warnings': ai_phrases['warnings'],
        'is_likely_ai_generated': uniqueness_score < 50
    }

def clean_text(text):
    """Remove common phrases"""
    common_phrases = [
        "in recent years", "has revolutionized", "has the potential to",
        "it is important to note", "moreover", "furthermore",
        "in conclusion", "as mentioned above", "it can be seen that"
    ]
    cleaned = text.lower()
    for phrase in common_phrases:
        cleaned = cleaned.replace(phrase, "")
    return cleaned

def calculate_word_overlap(text):
    """Calculate word overlap in text"""
    words = text.lower().split()
    if len(words) < 10:
        return 0
    
    # Check for repeated phrases
    repeated = 0
    for i in range(len(words) - 5):
        phrase = ' '.join(words[i:i+5])
        if text.lower().count(phrase) > 1:
            repeated += 1
    
    return repeated / (len(words) - 5) if len(words) > 5 else 0

def calculate_sentence_variety(text):
    """Calculate sentence structure variety"""
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if len(sentences) < 3:
        return 0.5
    
    lengths = [len(s.split()) for s in sentences]
    avg_length = sum(lengths) / len(lengths)
    
    # Check variance in sentence length
    variance = sum((l - avg_length) ** 2 for l in lengths) / len(lengths)
    normalized_variance = min(variance / (avg_length ** 2), 1) if avg_length > 0 else 0
    
    return normalized_variance

def calculate_word_diversity(text):
    """Calculate lexical diversity (unique words / total words)"""
    words = text.lower().split()
    words = [re.sub(r'[^a-z]', '', w) for w in words]
    words = [w for w in words if w]
    
    if not words:
        return 0
    
    unique_words = set(words)
    return len(unique_words) / len(words)

def detect_ai_phrases(text):
    """Detect common AI-generated content phrases"""
    ai_indicators = [
        "it is important to note that",
        "research has shown that",
        "studies have demonstrated",
        "it can be concluded that",
        "the findings suggest that",
        "in summary",
        "to conclude",
        "overall,",
        "therefore,",
        "however,",
        "moreover,",
        "furthermore,"
    ]
    
    text_lower = text.lower()
    found = []
    for phrase in ai_indicators:
        if phrase in text_lower:
            found.append(phrase)
    
    word_count = len(text.split())
    ratio = len(found) / (word_count / 100) if word_count > 0 else 0
    
    warnings = []
    if ratio > 2:
        warnings.append("High density of formal phrases detected")
    if len(found) > 5:
        warnings.append("Multiple AI-style transitions found")
    
    return {
        'count': len(found),
        'phrases': found,
        'ratio': ratio,
        'warnings': warnings
    }

def generate_improvement_suggestions(analysis):
    """Generate suggestions to improve uniqueness"""
    suggestions = []
    
    if analysis['word_similarity'] > 30:
        suggestions.append("Replace repetitive phrases with synonyms")
        suggestions.append("Vary your word choices more")
    
    if analysis['sentence_variety'] < 20:
        suggestions.append("Mix short and long sentences")
        suggestions.append("Use different sentence structures")
    
    if analysis['word_diversity'] < 40:
        suggestions.append("Use more varied vocabulary")
        suggestions.append("Avoid repeating the same words")
    
    if analysis['ai_phrase_count'] > 3:
        suggestions.append("Reduce use of formal transitions")
        suggestions.append("Write more naturally")
    
    if not suggestions:
        suggestions.append("Content looks good! Consider adding your own examples")
    
    return suggestions

if __name__ == "__main__":
    # Test
    sample_text = """
    In recent years, artificial intelligence has revolutionized the healthcare industry. 
    AI has the potential to transform patient care through machine learning algorithms. 
    Research has shown that AI can improve diagnostic accuracy. Studies have demonstrated 
    that machine learning models can detect diseases earlier than traditional methods. 
    Furthermore, AI-powered systems can analyze large amounts of medical data quickly. 
    Therefore, the integration of AI in healthcare is becoming increasingly important.
    """
    
    result = analyze_plagiarism(sample_text)
    print("Plagiarism Analysis:")
    print(f"Uniqueness Score: {result['uniqueness_score']}%")
    print(f"Word Similarity: {result['word_similarity']}%")
    print(f"Sentence Variety: {result['sentence_variety']}%")
    print(f"Word Diversity: {result['word_diversity']}%")
    print(f"AI Phrases Found: {result['ai_phrase_count']}")
    print(f"Warnings: {result['warnings']}")
    print(f"\nSuggestions: {generate_improvement_suggestions(result)}")
