from tools.local_plagiarism_checker import check_plagiarism

# Read existing output
with open('outputs/AI_in_Healthcare_zero.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Check plagiarism
result = check_plagiarism(content)
print('=== PLAGIARISM CHECK ===')
print(f'Score: {result["score"]}')
print(f'AI patterns: {result["ai_count"]}')
print(f'Human patterns: {result["human_count"]}')
print(f'Issues: {result["issues"][:5]}')