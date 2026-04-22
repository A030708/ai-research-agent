"""
Humanizer Inference Script
Use the trained model to humanize new text
"""

import torch
from transformers import GPT2LMHeadModel, GPT2Tokenizer

# Load model
print("Loading trained model...")
model_path = "./humanizer_model"

try:
    tokenizer = GPT2Tokenizer.from_pretrained(model_path)
    model = GPT2LMHeadModel.from_pretrained(model_path)
    print("Model loaded successfully!")
except:
    print("No trained model found. Using base GPT-2...")
    tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
    model = GPT2LMHeadModel.from_pretrained("gpt2")

tokenizer.pad_token = tokenizer.eos_token

def humanize_with_model(text, max_length=200):
    """Use GPT-2 to paraphrase text"""
    prompt = f"Original: {text}\nHumanized:"
    
    inputs = tokenizer(prompt, return_tensors="pt", max_length=512, truncation=True)
    
    with torch.no_grad():
        outputs = model.generate(
            inputs["input_ids"],
            max_length=max_length,
            num_return_sequences=1,
            temperature=0.8,
            top_k=50,
            top_p=0.95,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id
        )
    
    generated = tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    # Extract humanized part
    if "Humanized:" in generated:
        result = generated.split("Humanized:")[1].strip()
        return result
    return generated

# Also import our rule-based humanizer as backup
from tools.research_paper_humanizer import humanize_research_paper

def hybrid_humanize(text):
    """Combine model and rule-based humanization"""
    # First use rule-based
    rule_humanized = humanize_research_paper(text, passes=2)
    
    # Try model (if available)
    try:
        model_humanized = humanize_with_model(text)
        if len(model_humanized) > 10:
            return model_humanized
    except:
        pass
    
    return rule_humanized

# Test
if __name__ == "__main__":
    test_text = "Modern plagiarism and AI detectors don't just look for identical words; they analyze stylistic fingerprints."
    
    print("="*60)
    print("Testing Humanizer:")
    print("="*60)
    print(f"\nOriginal: {test_text}")
    print(f"\nRule-based: {humanize_research_paper(test_text, passes=2)}")
    print(f"\nHybrid: {hybrid_humanize(test_text)}")