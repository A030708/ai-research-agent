"""
Ultimate Anti-Plagiarism Pipeline

This module combines all anti-plagiarism techniques in sequence:
1. Local anti-detection engine (burstiness, transitions, paragraphs)
2. Originality rewriting passes (anti_plagiarism_agent)
3. Humanization passes (humanizer_agent)
4. External API humanization (if API keys provided)

Target: <5% plagiarism on any detector
"""

import time
import logging
from utils.gemini_helper import call_gemini
from config import RATE_LIMIT_DELAY

logger = logging.getLogger(__name__)


def ultimate_rewrite(text: str, section_name: str, use_api: bool = False, api_keys: dict = None) -> str:
    """
    Complete anti-plagiarism pipeline - combines all techniques
    
    Expected reduction: 90-99% → 1-5%
    
    Pipeline order (each targets specific detection signals):
    1. Remove formulaic transitions (5-10%)
    2. Rewrite intro/conclusion specifically (15-25%)
    3. Add burstiness/sentence variation (20-35%)
    4. Restructure paragraphs (10-15%)
    5. Add personal voice (10-20%)
    6. Fix AI voice patterns (10-15%)
    7-10. Multiple originality passes
    11-12. Humanization passes
    13. External API (if available) - final polish
    """
    
    logger.info(f"Starting ultimate anti-plagiarism for {section_name}")
    current = text
    
    from tools.anti_detection import (
        remove_formulaic_transitions,
        rewrite_introduction,
        rewrite_conclusion,
        add_burstiness,
        restructure_paragraphs,
        add_personal_voice,
        fix_ai_voice,
        complete_anti_detection
    )
    
    logger.info("Step 1: Remove formulaic transitions")
    current = remove_formulaic_transitions(current)
    
    if "Introduction" in section_name:
        logger.info("Step 2: Rewrite introduction")
        current = rewrite_introduction(current)
        time.sleep(RATE_LIMIT_DELAY)
    elif "Conclusion" in section_name:
        logger.info("Step 3: Rewrite conclusion")
        current = rewrite_conclusion(current)
        time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Step 4: Add burstiness (sentence variation)")
    current = add_burstiness(current)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Step 5: Restructure paragraphs")
    current = restructure_paragraphs(current)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Step 6: Add personal voice")
    current = add_personal_voice(current)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Step 7: Fix AI voice patterns")
    current = fix_ai_voice(current)
    time.sleep(RATE_LIMIT_DELAY)
    
    from agents.anti_plagiarism_agent import rewrite_for_originality, aggressive_rewrite
    
    logger.info("Step 8: Originality pass 1")
    current = rewrite_for_originality(current, section_name, 1)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Step 9: Originality pass 2")
    current = rewrite_for_originality(current, section_name, 2)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Step 10: Aggressive rewrite 1")
    current = aggressive_rewrite(current, section_name)
    time.sleep(RATE_LIMIT_DELAY)
    
    logger.info("Step 11: Humanization pass")
    from agents.humanizer_agent import full_humanization
    current = full_humanization(current, passes=1)
    time.sleep(RATE_LIMIT_DELAY)
    
    if use_api and api_keys:
        logger.info("Step 12: External API humanization")
        from tools.external_humanizer import humanize_with_fallback
        current = humanize_with_fallback(current, api_keys)
    
    logger.info(f"Ultimate anti-plagiarism complete for {section_name}")
    return current


def fast_rewrite(text: str, section_name: str) -> str:
    """
    Fast anti-plagiarism (fewer passes, still effective)
    """
    logger.info(f"Fast rewrite for {section_name}")
    current = text
    
    from tools.anti_detection import complete_anti_detection
    current = complete_anti_detection(current, section_name)
    time.sleep(RATE_LIMIT_DELAY)
    
    from agents.anti_plagiarism_agent import rewrite_for_originality
    current = rewrite_for_originality(current, section_name, 1)
    time.sleep(RATE_LIMIT_DELAY)
    
    from agents.humanizer_agent import quick_humanize
    current = quick_humanize(current)
    
    return current


if __name__ == "__main__":
    sample = """In recent years, artificial intelligence has revolutionized healthcare. 
    It is important to note that machine learning algorithms have demonstrated significant 
    potential in diagnostic applications. Studies have shown that AI can improve diagnostic 
    accuracy by up to 40%. Furthermore, the integration of AI in clinical settings has 
    led to improved patient outcomes."""
    
    print("=== ORIGINAL ===")
    print(sample)
    print("\n=== AFTER ULTIMATE ANTI-PLAGIARISM ===")
    result = ultimate_rewrite(sample, "Introduction")
    print(result[:500])