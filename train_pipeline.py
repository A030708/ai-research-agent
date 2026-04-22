"""
Training Pipeline for Humanizer Model
"""

import os
import json
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    GPT2LMHeadModel, 
    GPT2Tokenizer,
    Trainer,
    TrainingArguments,
    DataCollatorForLanguageModeling,
    EarlyStoppingCallback
)
import pandas as pd

# Create output directories
os.makedirs("model_checkpoints", exist_ok=True)
os.makedirs("logs", exist_ok=True)

# Check device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")
if device.type == "cuda":
    print(f"GPU: {torch.cuda.get_device_name(0)}")
    print(f"VRAM: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")

# Load merged dataset
print("\n" + "="*60)
print("LOADING DATASET")
print("="*60)

def load_dataset(file_path):
    data = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            try:
                data.append(json.loads(line))
            except:
                pass
    return data

dataset = load_dataset("dataset/merged_training.jsonl")
print(f"Loaded {len(dataset)} samples")

# Prepare training data with special format
TRAIN_FILE = "dataset/train_format.txt"

print("\n" + "="*60)
print("PREPARING TRAINING DATA")
print("="*60)

with open(TRAIN_FILE, "w", encoding="utf-8") as f:
    for item in dataset:
        # Format: [Original] text [/Original] [Humanized] text [/Humanized]
        text = f"[Original] {item.get('original', item.get('input', ''))} [Humanized] {item.get('humanized', item.get('output', ''))}"
        f.write(text + "\n")

print(f"Training data saved to {TRAIN_FILE}")

# Custom Dataset class
class TextDataset(Dataset):
    def __init__(self, file_path, tokenizer, max_length=256):
        self.tokenizer = tokenizer
        self.max_length = max_length
        self.examples = []
        
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    self.examples.append(line.strip())
        
        print(f"Dataset size: {len(self.examples)}")
    
    def __len__(self):
        return len(self.examples)
    
    def __getitem__(self, idx):
        text = self.examples[idx]
        
        # Tokenize
        encodings = self.tokenizer(
            text,
            truncation=True,
            max_length=self.max_length,
            padding="max_length",
            return_tensors="pt"
        )
        
        input_ids = encodings["input_ids"].squeeze()
        attention_mask = encodings["attention_mask"].squeeze()
        labels = input_ids.clone()
        
        return {
            "input_ids": input_ids,
            "attention_mask": attention_mask,
            "labels": labels
        }

# Initialize tokenizer
print("\n" + "="*60)
print("LOADING MODEL")
print("="*60)

model_name = "distilgpt2"  # Smaller model for limited VRAM
tokenizer = GPT2Tokenizer.from_pretrained(model_name)
model = GPT2LMHeadModel.from_pretrained(model_name)

# Set pad token
tokenizer.pad_token = tokenizer.eos_token
model.config.pad_token_id = tokenizer.eos_token_id

print(f"Model: {model_name}")
print(f"Parameters: {model.num_parameters():,}")

# Create dataset
train_dataset = TextDataset(TRAIN_FILE, tokenizer, max_length=128)

# Training arguments (optimized for limited VRAM)
training_args = TrainingArguments(
    output_dir="./model_checkpoints",
    overwrite_output_dir=True,
    num_train_epochs=5,
    per_device_train_batch_size=4,
    per_device_eval_batch_size=4,
    gradient_accumulation_steps=2,
    learning_rate=5e-5,
    warmup_steps=50,
    logging_steps=20,
    save_steps=100,
    save_total_limit=2,
    logging_dir="./logs",
    report_to=["tensorboard"],
    fp16=False,  # Disable for stability
    load_best_model_at_end=True,
    metric_for_best_model="eval_loss",
    greater_is_better=False,
    evaluation_strategy="steps",
    eval_steps=100,
)

# Data collator
data_collator = DataCollatorForLanguageModeling(
    tokenizer=tokenizer,
    mlm=False,
)

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    data_collator=data_collator,
    train_dataset=train_dataset,
)

# Train
print("\n" + "="*60)
print("TRAINING")
print("="*60)

print("Starting training... This may take a while on CPU.")
print("Press Ctrl+C to skip training and use rule-based humanizer.")

try:
    trainer.train()
except KeyboardInterrupt:
    print("\nTraining interrupted. Saving current model...")

# Save model
MODEL_DIR = "./humanizer_trained"
print(f"\nSaving model to {MODEL_DIR}...")
model.save_pretrained(MODEL_DIR)
tokenizer.save_pretrained(MODEL_DIR)

print("Training complete!")
print(f"Model saved to: {MODEL_DIR}")