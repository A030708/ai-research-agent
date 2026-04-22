"""
Centralized configuration for the AI Research Agent.
All settings in one place — easy to tune without touching code.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ── API Configuration ──
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = "gemini-2.0-flash"

# ── External Humanizer API (Optional) ──
# Get free API key from https://aihumanizerapi.com/ (10K words/month free)
HUMANIZER_API_KEY = os.getenv("HUMANIZER_API_KEY")
# Get free API key from https://aifreetextpro.com/ (5K words/day free)
AIFREETEXTPRO_API_KEY = os.getenv("AIFREETEXTPRO_API_KEY")
USE_EXTERNAL_HUMANIZER = bool(HUMANIZER_API_KEY or AIFREETEXTPRO_API_KEY)

# ── Generation Settings ──
TEMPERATURE_PLANNING = 0.7     # Creative for outlines
TEMPERATURE_WRITING = 0.6      # Balanced for writing
TEMPERATURE_REVIEWING = 0.3    # Strict for review

# ── Anti-Plagiarism Settings ──
ANTIPLAGIARISM_PASSES = 4      # Number of rewriting passes
HUMANIZER_PASSES = 2           # Number of humanization passes
USE_COMPREHENSIVE_PIPELINE = True  # Use all layers

# ── Research Settings ──
MAX_ARXIV_RESULTS = 15
VECTOR_DB_PATH = "./chroma_db"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
VECTOR_SEARCH_RESULTS = 5

# ── Section Word Counts ──
SECTION_WORD_COUNTS = {
    "Abstract": 200,
    "Introduction": 600,
    "Literature Review": 800,
    "Methodology": 600,
    "Results and Discussion": 700,
    "Conclusion": 400,
    "Future Scope": 300,
}

# ── Retry Settings ──
MAX_RETRIES = 5
INITIAL_RETRY_DELAY = 10       # seconds
RETRY_BACKOFF_FACTOR = 2       # exponential backoff multiplier
RATE_LIMIT_DELAY = 3           # delay between API calls (seconds)

# ── Output Settings ──
OUTPUT_DIR = "outputs"
