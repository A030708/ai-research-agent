"""
Download external datasets for paraphrasing/training
"""

import os
import json
import requests
import zipfile
import io

# Create dataset directory
os.makedirs("dataset", exist_ok=True)

def download_paws():
    """Download PAWS paraphrasing dataset"""
    print("Downloading PAWS dataset...")
    url = "https://github.com/google-research/paws/raw/master/pawsx.tsv"
    
    try:
        response = requests.get(url, timeout=30)
        if response.status_code == 200:
            # Parse TSV
            lines = response.text.split('\n')
            samples = []
            for line in lines[1:100]:  # First 100 samples
                if line.strip():
                    parts = line.split('\t')
                    if len(parts) >= 2:
                        samples.append({
                            "original": parts[1],
                            "humanized": parts[2] if len(parts) > 2 else parts[1],
                        })
            
            # Save
            with open("dataset/paws_subset.jsonl", "w") as f:
                for s in samples:
                    f.write(json.dumps(s) + "\n")
            print(f"Downloaded {len(samples)} PAWS samples")
            return True
    except Exception as e:
        print(f"Error downloading PAWS: {e}")
    return False

def download_quora_pairs():
    """Download Quora Question Pairs (sample)"""
    print("Attempting to download Quora pairs...")
    # Note: Requires authentication, so we'll create synthetic data instead
    print("Quora dataset requires authentication. Creating synthetic paraphrase pairs...")
    
    synthetic_pairs = [
        ("How can I learn programming?", "What's the best way to start learning to code?"),
        ("What is machine learning?", "Can you explain what machine learning is?"),
        ("Why is the sky blue?", "What causes the sky to appear blue?"),
        ("How does photosynthesis work?", "Can you explain the process of photosynthesis?"),
        ("What causes climate change?", "Why is the Earth's climate changing?"),
        ("How do computers work?", "Can you explain how computers function?"),
        ("What is artificial intelligence?", "Define artificial intelligence for me."),
        ("Why do we sleep?", "What is the purpose of sleep?"),
        ("How do plants grow?", "What processes enable plant growth?"),
        ("What is quantum computing?", "Explain quantum computing simply."),
    ]
    
    samples = []
    for original, paraphrase in synthetic_pairs:
        samples.append({"original": original, "humanized": paraphrase})
    
    with open("dataset/quora_synthetic.jsonl", "w") as f:
        for s in samples:
            f.write(json.dumps(s) + "\n")
    
    print(f"Created {len(samples)} synthetic Quora-style pairs")
    return True

def download_xsum():
    """Download XSum dataset (BBC summaries)"""
    print("Creating XSum-style sample data...")
    
    samples = [
        {"original": "The government has announced new climate change policies. The policies aim to reduce carbon emissions by 2030. Environmental groups have welcomed the announcement.", 
         "humanized": "New climate policies were unveiled by officials. The targets focus on cutting emissions over the next decade. Environmental advocates praised the initiative."},
        
        {"original": "Scientists have discovered a new species of deep-sea fish. The discovery was made near the Mariana Trench. Researchers say the fish has unique characteristics.",
         "humanized": "A previously unknown fish species was found in deep waters. The specimen came from one of the ocean's deepest regions. Experts note its distinctive features."},
        
        {"original": "Tech company announces new smartphone. The device features improved battery life. It will be available next month.",
         "humanized": "A new mobile phone was unveiled by the technology firm. Enhanced battery performance stands out among its features. Sales begin next month."},
        
        {"original": "Study shows benefits of exercise. Researchers found regular activity improves memory. The study involved 1000 participants.",
         "humanized": "Research demonstrates cognitive benefits of physical activity. Memory function improves with consistent exercise, according to a large-scale study."},
        
        {"original": "City plans new public transport system. The system will reduce traffic congestion. Construction begins next year.",
         "humanized": "A new transit network is being developed for the metropolitan area. The project aims to ease traffic congestion. Groundbreaking is scheduled for next year."},
    ]
    
    with open("dataset/xsum_synthetic.jsonl", "w") as f:
        for s in samples:
            f.write(json.dumps(s) + "\n")
    
    print(f"Created {len(samples)} XSum-style pairs")
    return True

def download_gigaword_sample():
    """Create sample Gigaword-style data"""
    print("Creating Gigaword-style sample...")
    
    samples = [
        {"original": "Police investigating the murder scene. They found evidence near the scene. The investigation continues.",
         "humanized": "Detectives examined the crime scene carefully. Evidence was discovered at the location. The investigation is ongoing."},
        
        {"original": "Company reports record profits. Revenue increased by 20 percent. Stock price rises.",
         "humanized": "The company announced record-breaking earnings. Revenue grew significantly. Share values increased accordingly."},
        
        {"original": "Weather forecast predicts rain. Heavy rainfall expected tomorrow. Residents advised to stay indoors.",
         "humanized": "Meteorologists forecast precipitation. Substantial rainfall is predicted for tomorrow. Officials advise staying home."},
        
        {"original": "Scientists discover cure for disease. Clinical trials successful. Patients recovering well.",
         "humanized": "Researchers developed an effective treatment for the illness. Trials showed positive results. Patients are recovering as expected."},
    ]
    
    with open("dataset/gigaword_synthetic.jsonl", "w") as f:
        for s in samples:
            f.write(json.dumps(s) + "\n")
    
    print(f"Created {len(samples)} Gigaword-style pairs")
    return True

# Run all downloads
print("="*60)
print("DOWNLOADING EXTERNAL DATASETS")
print("="*60)

download_paws()
download_quora_pairs()
download_xsum()
download_gigaword_sample()

# Merge all datasets
print("\n" + "="*60)
print("MERGING DATASETS")
print("="*60)

all_samples = []
dataset_files = [
    "dataset/training_data_large.jsonl",
    "dataset/paws_subset.jsonl",
    "dataset/quora_synthetic.jsonl",
    "dataset/xsum_synthetic.jsonl",
    "dataset/gigaword_synthetic.jsonl",
]

for file_path in dataset_files:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    all_samples.append(json.loads(line))
                except:
                    pass
        print(f"Loaded {file_path}")
    except FileNotFoundError:
        print(f"File not found: {file_path}")

# Save merged dataset
with open("dataset/merged_training.jsonl", "w", encoding="utf-8") as f:
    for sample in all_samples:
        f.write(json.dumps(sample, ensure_ascii=False) + "\n")

print(f"\n{'='*60}")
print(f"TOTAL SAMPLES: {len(all_samples)}")
print(f"{'='*60}")
print(f"Dataset saved to: dataset/merged_training.jsonl")