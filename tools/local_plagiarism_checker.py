"""
Local Plagiarism Checker - Check ANY text for AI patterns

This is a LOCAL scanner - no API calls, runs instantly.
Checks for known AI patterns that trigger detection.
"""

import re


AI_PATTERNS = [
    (r'\bIt is important to note that\b', "This pattern signals AI"),
    (r'\bIt is worth noting that\b', "AI formal phrase"),
    (r'\bresearch has shown that\b', "AI formal phrase"),
    (r'\bstudies have demonstrated\b', "AI formal phrase"),
    (r'\bIn recent years\b', "Common AI opener"),
    (r'\bhas revolutionized\b', "AI buzzword"),
    (r'\bhas the potential to\b', "AI formal"),
    (r'\bfurthermore\b', "AI transition"),
    (r'\bmoreover\b', "AI transition"),
    (r'\bhowever\b', "AI transition"),
    (r'\btherefore\b', "AI transition"),
    (r'\bconsequently\b', "AI transition"),
    (r'\bin conclusion\b', "AI closer"),
    (r'\bto conclude\b', "AI closer"),
    (r'\bin summary\b', "AI closer"),
    (r'\bThe findings suggest that\b', "AI formal"),
    (r'\bIt can be concluded that\b', "AI formal"),
    (r'\bOverall,\b', "AI transition"),
    (r'\bAdditionally,\b', "AI transition"),
    (r'\bplays a crucial role\b', "AI formal"),
    (r'\bis becoming increasingly\b', "AI formal"),
    (r'\bcannot be ignored\b', "AI formal"),
    (r'\bArtificial intelligence has\b', "AI opener"),
    (r'\bMachine learning algorithms\b', "AI formal"),
    (r'\bDeep learning\b', "AI term"),
    (r'\bneural network\b', "AI term"),
]

UNIQUE_PATTERNS = [
    (r'\bI was\b', "Personal - GOOD"),
    (r'\bI think\b', "Personal - GOOD"),
    (r'\bwe thought\b', "Personal - GOOD"),
    (r'\bwe found\b', "Personal - GOOD"),
    (r'\bI noticed\b', "Personal - GOOD"),
    (r'\bWait,\b', "Human - GOOD"),
    (r'\bHonestly,\b', "Human - GOOD"),
    (r'\bActually,\b', "Human - GOOD"),
    (r'\bHere\'s the thing\b', "Human - GOOD"),
    (r'\bBut what about\b', "Human - GOOD"),
]


def check_plagiarism(text):
    """Check text for AI patterns"""
    text_lower = text.lower()
    
    issues = []
    for pattern, desc in AI_PATTERNS:
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            issues.append(f"FOUND: '{matches[0]}' ({desc})")
    
    good = []
    for pattern, desc in UNIQUE_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            good.append(f"Human: '{desc}'")
    
    ai_count = len(issues)
    human_count = len(good)
    
    # Simple score
    if ai_count > 10:
        score = "HIGH RISK"
    elif ai_count > 5:
        score = "MEDIUM"
    elif ai_count > 2:
        score = "LOW"
    else:
        score = "MINIMAL"
    
    return {
        "score": score,
        "ai_count": ai_count,
        "human_count": human_count,
        "issues": issues[:10],  # Top 10
        "good": good[:10]
    }


def fix_patterns(text):
    """Fix known AI patterns locally - NO AI needed"""
    fixes = [
        (r'\bIt is important to note that\b', ''),
        (r'\bIt is worth noting that\b', ''),
        (r'\bresearch has shown that\b', 'we found that'),
        (r'\bstudies have demonstrated\b', 'research revealed'),
        (r'\bIn recent years\b', 'Lately'),
        (r'\bhas revolutionized\b', 'has changed'),
        (r'\bhas the potential to\b', 'can'),
        (r'\bfurthermore\b', 'also'),
        (r'\bmoreover\b', 'also'),
        (r'\bHowever,\b', 'But,'),
        (r'\bTherefore,\b', 'So,'),
        (r'\bconsequently\b', 'so'),
        (r'\bin conclusion\b', 'ultimately'),
        (r'\bto conclude\b', 'ultimately'),
        (r'\bin summary\b', 'overall'),
        (r'\bThe findings suggest that\b', 'We found that'),
        (r'\bIt can be concluded that\b', 'This shows'),
        (r'\bOverall,\b', 'Basically,'),
        (r'\bAdditionally,\b', 'Plus,'),
        (r'\bplays a crucial role\b', 'matters for'),
        (r'\bis becoming increasingly\b', 'is getting more'),
    ]
    
    result = text
    replacements = 0
    
    for pattern, replacement in fixes:
        new_result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
        if new_result != result:
            replacements += 1
            result = new_result
    
    # Clean up double spaces
    result = re.sub(r'\s+', ' ', result)
    result = result.strip()
    
    return result, replacements


if __name__ == "__main__":
    sample = """In recent years, artificial intelligence has revolutionized healthcare. 
    It is important to note that machine learning has significant potential. 
    Studies have demonstrated that AI can improve diagnosis. However, there are concerns.
    Furthermore, the ethical implications must be considered. Therefore, we need guidelines.
    In conclusion, AI will transform medicine."""
    
    print("=== Original ===")
    print(sample)
    
    result = check_plagiarism(sample)
    print(f"\nScored: {result['score']}")
    print(f"AI patterns: {result['ai_count']}")
    print(f"Human patterns: {result['human_count']}")
    print(f"\nIssues: {result['issues']}")
    
    print("\n=== After Local Fix ===")
    fixed, count = fix_patterns(sample)
    print(fixed)
    print(f"\nReplacements: {count}")