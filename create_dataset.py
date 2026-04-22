import os
import json
import random
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import GPT2LMHeadModel, GPT2Tokenizer, Trainer, TrainingArguments
from tqdm import tqdm

# Create output directory
os.makedirs("dataset", exist_ok=True)

# Sample research paper texts (original AI-generated style)
ORIGINAL_TEXTS = [
    """Modern plagiarism and AI detectors don't just look for identical words; they analyze stylistic fingerprints. Simply swapping synonyms will not get you below 10%. Your project must focus on structural transformation.""",
    
    """Artificial intelligence has revolutionized healthcare. However, it is important to note that studies have demonstrated significant potential. Furthermore, research has shown that AI can improve diagnosis accuracy.""",
    
    """In recent years, machine learning has transformed various industries. The technology has been featured in major publications. Additionally, the ability to generate text showcases how AI contributes to better outcomes.""",
    
    """Natural language processing is a subset of artificial intelligence that focuses on enabling machines to understand human language. It utilizes deep learning algorithms to analyze text data. The process involves tokenization, embedding, and prediction.""",
    
    """The study examines the relationship between sleep and academic performance. Results indicate that students who get more sleep tend to perform better academically. This correlation is statistically significant.""",
    
    """Climate change poses a significant threat to global ecosystems. Rising temperatures affect wildlife populations. Consequently, many species are adapting to new environmental conditions.""",
    
    """Economic theory suggests that supply and demand determine prices. When supply exceeds demand, prices tend to fall. Conversely, when demand exceeds supply, prices typically rise.""",
    
    """The human brain contains approximately 86 billion neurons. These neurons communicate through electrical signals. The process enables cognitive functions including memory, reasoning, and decision-making.""",
    
    """Blockchain technology provides a decentralized ledger system. Each block contains a cryptographic hash of the previous block. This ensures data integrity and transparency.""",
    
    """Quantum computing utilizes quantum mechanics to perform computations. Qubits can exist in multiple states simultaneously. This enables parallel processing of complex problems.""",
    
    """Photography evolved from daguerreotypes to digital sensors. Early cameras required long exposure times. Modern smartphones capture images instantly with high resolution.""",
    
    """The industrial revolution transformed manufacturing processes. Factory systems replaced hand production. This led to increased efficiency and lower costs.""",
    
    """Photosynthesis converts sunlight into chemical energy. Plants absorb carbon dioxide and release oxygen. This process is essential for life on Earth.""",
    
    """The internet enables global communication networks. Data transmits through packets across servers. This infrastructure connects billions of users worldwide.""",
    
    """Statistical analysis reveals patterns in data. Researchers use hypothesis testing to validate findings. The results inform decision-making processes.""",
]

print("Loading humanizer tools...")
from tools.research_paper_humanizer import humanize_research_paper

# Generate humanized versions
print("Generating humanized versions...")
dataset = []

for text in tqdm(ORIGINAL_TEXTS):
    # Generate multiple variations
    for _ in range(5):
        humanized = humanize_research_paper(text, passes=random.randint(2, 3))
        dataset.append({
            "original": text,
            "humanized": humanized,
            "style": "academic_to_human"
        })
        # Also create reverse (human to more formal)
        dataset.append({
            "original": humanized,
            "humanized": text,
            "style": "human_to_academic"
        })

# Save dataset
print(f"Saving {len(dataset)} samples...")
with open("dataset/training_data.jsonl", "w") as f:
    for item in dataset:
        f.write(json.dumps(item) + "\n")

print(f"Dataset saved to dataset/training_data.jsonl")
print(f"Total samples: {len(dataset)}")

# Show few examples
print("\n--- Sample Examples ---")
for i in range(3):
    print(f"\nOriginal: {dataset[i]['original'][:100]}...")
    print(f"Humanized: {dataset[i]['humanized'][:100]}...")
    print(f"Style: {dataset[i]['style']}")