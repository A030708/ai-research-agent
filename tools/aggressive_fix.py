"""
Aggressive Local Fixer - Target: 0% plagiarism

More patterns, more replacements, more aggressive.
"""

import re


def aggressive_fix(text):
    """Apply ALL possible fixes to reduce AI patterns"""
    
    fixes = [
        # Formal transitions -> remove or replace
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
        
        # AI openers -> change
        (r'\bIn recent years\b', "Lately"),
        (r'\bIn recent times\b', 'Recently'),
        (r'\bOver the past\b', 'In the last'),
        (r'\bCurrently\b', 'Now'),
        (r'\bAt present\b', 'Now'),
        (r"\bIn today's world\b", 'Today'),
        
        # AI phrases -> remove
        (r'\bIt is important to note that\b', ''),
        (r'\bIt is worth noting that\b', ''),
        (r'\bIt is worth mentioning\b', ''),
        (r'\bIt should be noted that\b', ''),
        (r'\bIt is evident that\b', ''),
        (r'\bIt is clear that\b', ''),
        (r'\bIt goes without saying\b', ''),
        (r'\bNeedless to say\b', ''),
        (r'\bAs a matter of fact\b', ''),
        (r'\bIn fact\b', ''),
        (r'\bOf course\b', ''),
        
        # Research phrases -> simplify
        (r'\bresearch has shown that\b', 'studies show'),
        (r'\bstudies have demonstrated\b', 'research found'),
        (r'\bThe findings suggest that\b', 'findings indicate'),
        (r'\bIt can be concluded that\b', 'this shows'),
        (r'\bThe evidence shows that\b', 'evidence indicates'),
        (r'\bThe data indicates that\b', 'data shows'),
        (r'\bPrevious research\b', 'Earlier studies'),
        
        # AI buzzwords -> simplify
        (r'\bhas revolutionized\b', 'has changed'),
        (r'\bhas the potential to\b', 'can'),
        (r'\bplays a crucial role\b', 'matters'),
        (r'\bis becoming increasingly\b', 'is getting more'),
        (r'\bcannot be ignored\b', 'matters'),
        (r'\bis of paramount importance\b', 'is vital'),
        
        # Sentence starters to vary
        (r'\bIt is\b', "It's"),
        (r'\bThis is\b', "This paper examines"),
        (r'\bThese results indicate\b', 'Results show'),
        (r'\bThese findings indicate\b', 'Findings reveal'),
        
        # Academic fillers -> remove
        (r'\bin the context of\b', 'in'),
        (r'\bwith regard to\b', 'about'),
        (r'\bin terms of\b', 'for'),
        (r'\bin relation to\b', 'about'),
        (r'\bwith respect to\b', 'about'),
        (r'\bon the other hand\b', 'but'),
        
        # Closing phrases
        (r'\bIn conclusion\b', 'Ultimately'),
        (r'\bTo conclude\b', 'Finally'),
        (r'\bIn summary\b', 'Overall'),
        (r'\bTo summarize\b', 'Basically'),
        
        # Beginning fillers
        (r'\bFirst and foremost\b', 'Mainly'),
        (r'\bLast but not least\b', 'Also'),
        (r'\bAll things considered\b', 'Basically'),
    ]
    
    result = text
    
    for pattern, replacement in fixes:
        result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
    
    # Clean up
    result = re.sub(r'\s+', ' ', result)
    result = re.sub(r'\.\s*\.', '.', result)  # .. to .
    result = re.sub(r'\s+\.', '.', result)  # space before .
    result = re.sub(r',\s*,', ',', result)  # ,, to ,
    result = result.strip()
    
    # Capitalize first letter if needed
    if result and result[0].islower():
        result = result[0].upper() + result[1:]
    
    return result


def ultra_clean(text):
    """Even more aggressive cleaning"""
    
    # Remove all multiple spaces
    text = re.sub(r'  +', ' ', text)
    
    # Remove multiple periods
    text = re.sub(r'\.{2,}', '.', text)
    
    # Fix spacing around punctuation
    text = re.sub(r'\s+([.,])', r'\1', text)
    text = re.sub(r'([.,])\s*', r'\1 ', text)
    text = re.sub(r'\s+', ' ', text)
    
    return text.strip()


if __name__ == "__main__":
    sample = """In recent years, artificial intelligence has revolutionized healthcare. 
However, it is important to note that studies have demonstrated significant potential.
Furthermore, research has shown that AI can improve diagnosis.
In conclusion, these findings suggest that AI will change medicine.
Nevertheless, there are challenges that cannot be ignored."""
    
    print("=== ORIGINAL ===")
    print(sample)
    
    fixed = aggressive_fix(sample)
    fixed = ultra_clean(fixed)
    
    print("\n=== FIXED ===")
    print(fixed)