"""
Run script — Generates a paper with full pipeline including review step.
"""
from main import generate_paper

if __name__ == "__main__":
    topic = "AI in Healthcare"
    paper = generate_paper(topic, num_papers=15, enable_review=True)
    print("\n" + "="*60)
    print("🎉 PAPER GENERATED SUCCESSFULLY!")
    print(f"📊 Word count: {len(paper.split())}")
    print("="*60)