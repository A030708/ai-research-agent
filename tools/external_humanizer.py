"""
External Humanizer API Integration

Best free APIs for bypassing AI detection:
1. AI Free Text Pro - 5,000 words/day, 96% bypass rate (RECOMMENDED)
2. Zlvox AI Humanizer - Unlimited, free
3. TextHumanizer.pro - 500 words/month

Sign up for free API keys:
- AI Free Text Pro: https://aifreetextpro.com/
- Zlvox: https://zlvox.com/tools/ai-humanizer
"""

import requests
import logging
import time

logger = logging.getLogger(__name__)


AI_FREE_TEXT_PRO_API = "https://aifreetextpro.com/api/v1/bypass"
TEXT_HUMANIZER_API = "https://texthumanizer.pro/api/v1/humanize"


def humanize_ai_free_text_pro(text: str, api_key: str = None) -> str:
    """
    Use AI Free Text Pro API
    Free tier: 5,000 words/day
    Bypass rate: 96%
    """
    if not api_key:
        logger.warning("AI Free Text Pro API key not provided")
        return text
    
    try:
        response = requests.post(
            AI_FREE_TEXT_PRO_API,
            json={"text": text, "api_key": api_key},
            timeout=60
        )
        if response.status_code == 200:
            result = response.json()
            return result.get("result", text)
        else:
            logger.warning(f"AI Free Text Pro API error: {response.status_code}")
            return text
    except Exception as e:
        logger.warning(f"AI Free Text Pro API exception: {e}")
        return text


def humanize_text_humanizer(text: str, api_key: str = None) -> str:
    """
    Use TextHumanizer.pro API
    Free tier: 500 words/month
    Bypass rate: 94%
    """
    if not api_key:
        logger.warning("TextHumanizer API key not provided")
        return text
    
    try:
        response = requests.post(
            TEXT_HUMANIZER_API,
            json={"text": text, "api_key": api_key},
            timeout=60
        )
        if response.status_code == 200:
            result = response.json()
            return result.get("result", text)
        else:
            logger.warning(f"TextHumanizer API error: {response.status_code}")
            return text
    except Exception as e:
        logger.warning(f"TextHumanizer API exception: {e}")
        return text


def humanize_with_fallback(text: str, api_keys: dict) -> str:
    """
    Try multiple humanizers with fallback
    """
    if api_keys.get("aifreetextpro"):
        result = humanize_ai_free_text_pro(text, api_keys["aifreetextpro"])
        if result != text:
            return result
    
    if api_keys.get("texthumanizer"):
        result = humanize_text_humanizer(text, api_keys["texthumanizer"])
        if result != text:
            return result
    
    return text


if __name__ == "__main__":
    sample = "In recent years, artificial intelligence has revolutionized healthcare."
    
    print("Testing external API (need API keys for actual use)")
    print("Sample text:", sample)
    print("\nTo use these APIs:")
    print("1. Sign up at https://aifreetextpro.com/")
    print("2. Get your free API key")
    print("3. Add to .env file: AIFREETEXTPRO_API_KEY=your_key")