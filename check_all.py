from tools.local_plagiarism_checker import check_plagiarism
import os

for f in os.listdir("outputs"):
    if f.endswith(".txt"):
        with open(f"outputs/{f}", "r", encoding="utf-8") as file:
            content = file.read()
        result = check_plagiarism(content)
        print(f"\n=== {f} ===")
        print(f"Score: {result['score']}")
        print(f"AI patterns: {result['ai_count']}")
        print(f"Human patterns: {result['human_count']}")