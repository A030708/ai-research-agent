import os
import json
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import GPT2LMHeadModel, GPT2Tokenizer, Trainer, TrainingArguments
from transformers import DataCollatorForLanguageModeling
import pandas as pd

# Load dataset
print("Loading dataset...")
data = []
with open("dataset/training_data.jsonl", "r") as f:
    for line in f:
        data.append(json.loads(line))

print(f"Loaded {len(data)} samples")

# Format for training - input: original, target: humanized
TRAIN_DATA_FILE = "dataset/train.txt"

# Create training text file with format
print("Creating training file...")
with open(TRAIN_DATA_FILE, "w", encoding="utf-8") as f:
    for item in data:
        # Format: Convert original to humanized
        text = f"Original: {item['original']}\nHumanized: {item['humanized']}\n"
        f.write(text)

print(f"Training file saved to {TRAIN_DATA_FILE}")

# Check if GPU available
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

# Load tokenizer and model
print("\nLoading GPT-2 model...")
tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
model = GPT2LMHeadModel.from_pretrained("gpt2")

# Set pad token
tokenizer.pad_token = tokenizer.eos_token

# Load and tokenize data
print("Tokenizing data...")

class TextDataset(Dataset):
    def __init__(self, file_path, tokenizer, max_length=512):
        self.tokenizer = tokenizer
        self.max_length = max_length
        self.examples = []
        
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
        
        # Split into chunks
        lines = text.split("\n")
        for line in lines:
            if line.strip():
                encodings = tokenizer(
                    line,
                    truncation=True,
                    max_length=max_length,
                    padding="max_length",
                    return_tensors="pt"
                )
                self.examples.append({
                    "input_ids": encodings["input_ids"].squeeze(),
                    "attention_mask": encodings["attention_mask"].squeeze(),
                    "labels": encodings["input_ids"].squeeze()
                })
    
    def __len__(self):
        return len(self.examples)
    
    def __getitem__(self, idx):
        return self.examples[idx]

# Create datasets
train_dataset = TextDataset(TRAIN_DATA_FILE, tokenizer)
print(f"Training samples: {len(train_dataset)}")

# Training arguments
training_args = TrainingArguments(
    output_dir="./model_output",
    overwrite_output_dir=True,
    num_train_epochs=3,
    per_device_train_batch_size=2,
    warmup_steps=100,
    save_steps=500,
    save_total_limit=2,
    logging_steps=50,
    logging_dir="./logs",
    prediction_loss_only=True,
    fp16=False,
)

# Data collator
data_collator = DataCollatorForLanguageModeling(
    tokenizer=tokenizer,
    mlm=False,  # GPT-2 is not MLM
)

# Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    data_collator=data_collator,
    train_dataset=train_dataset,
)

# Train
print("\nStarting training...")
trainer.train()

# Save model
print("\nSaving model...")
model.save_pretrained("./humanizer_model")
tokenizer.save_pretrained("./humanizer_model")

print("Training complete! Model saved to ./humanizer_model")