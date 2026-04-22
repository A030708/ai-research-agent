"""
Quick run script — Generates a paper directly without user input.
Uses the same pipeline as main.py.
"""
from main import generate_paper

if __name__ == "__main__":
    topic = "AI in Healthcare"
    paper = generate_paper(topic, num_papers=10, enable_review=False)
    print("\n" + "="*60)
    print("🎉 PAPER GENERATED SUCCESSFULLY!")
    print(f"📊 Word count: {len(paper.split())}")
    print("="*60)