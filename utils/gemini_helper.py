"""
Shared Gemini API helper with exponential backoff retry logic.
All agents use this instead of creating their own clients.
"""
import time
import logging
from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL, MAX_RETRIES, INITIAL_RETRY_DELAY, RETRY_BACKOFF_FACTOR

logger = logging.getLogger(__name__)

# Single shared client instance
client = genai.Client(api_key=GEMINI_API_KEY)

def call_gemini(prompt: str, temperature: float = 0.6, model: str = None) -> str:
    """
    Call Gemini API with exponential backoff retry.
    Handles RESOURCE_EXHAUSTED (rate limits) and transient errors gracefully.
    """
    model = model or GEMINI_MODEL
    delay = INITIAL_RETRY_DELAY
    
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config={'temperature': temperature}
            )
            return response.text
        except Exception as e:
            error_msg = str(e)
            
            if "RESOURCE_EXHAUSTED" in error_msg:
                logger.warning(f"Rate limited (attempt {attempt}/{MAX_RETRIES}), waiting {delay}s...")
                print(f"   ⏳ Rate limited, waiting {delay}s before retry...")
                time.sleep(delay)
                delay *= RETRY_BACKOFF_FACTOR
            elif "UNAVAILABLE" in error_msg or "DEADLINE_EXCEEDED" in error_msg:
                logger.warning(f"Transient error (attempt {attempt}/{MAX_RETRIES}): {error_msg[:100]}")
                print(f"   ⏳ Temporary error, retrying in {delay}s...")
                time.sleep(delay)
                delay *= RETRY_BACKOFF_FACTOR
            else:
                logger.error(f"Non-retryable error: {error_msg[:200]}")
                raise
    
    raise Exception(f"Failed after {MAX_RETRIES} retries. Last error: rate limited")
