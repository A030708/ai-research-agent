from tools.research_paper_humanizer import humanize_research_paper

text = """1. Core Strategy: Algorithmic Understanding vs. Vocabulary Tricks
Modern plagiarism and AI detectors (like Turnitin or GPTZero) don't just look for identical words; they analyze stylistic fingerprints—sentence length uniformity, transition word patterns, and "burstiness" (variation in sentence complexity). Therefore, simply swapping synonyms will not get you below 10%. Your project must focus on structural transformation.

2. Free Technical Requirements & Tool Stack
Since your budget is zero, you'll build a workflow using a combination of free-tier web apps and open-source Python libraries.

Category Tool Recommendation Role in Project (Free Features)
Plagiarism Check Duplichecker Initial scan to identify specific flagged passages.
AI Humanizer/Rewriter NeuralWriter Free paraphrasing with multiple AI modes.
Grammar & Structure QuillBot Fluent paraphrasing to break repetitive AI-sentence structures.
Backend Engine (Code) TextHumanize Pure algorithmic rewriting using 38-stage pipeline.
Academic Reference Scribbr Free citation generator to ensure proper attribution.

3. Implementation Plan: 5-Step Workflow
To achieve <10% plagiarism, follow this iterative, manual-AI hybrid process.

Diagnostic Scan (Identify Risk): Run your raw content through Duplichecker. Note the exact percentage and highlight the sentences flagged in red.

Structural Humanization (Break the AI Pattern): AI text often has uniform sentence length. Manually split one long sentence into two short, impactful ones.

Algorithmic Rewriting (The Heavy Lifting): Feed the flagged paragraphs into NeuralWriter. Use the "Diff Checker" feature to see exactly what changed.

Citation Management (Prevent False Positives): Use Scribbr to double-check that all quotes and data have proper in-text citations.

Final Polish & Verification: Run the processed text through QuillBot Grammar Checker to fix any fluency errors.

4. Important Considerations
No Guarantee of Bypass: Most humanizer tools state in their terms that they cannot guarantee 100% undetectability by third-party detectors, as detection algorithms update weekly.

Data Privacy: Free online tools often process text on their servers. For confidential industry projects, using the TextHumanize Python library locally is safer.

Academic Integrity: If this is for a university or formal publication, ensure you are using these tools to refine your own original work."""

result = humanize_research_paper(text, passes=3)
print("="*70)
print("HUMANIZED RESEARCH PAPER TEXT:")
print("="*70)
print(result)
print("="*70)