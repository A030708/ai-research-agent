from fastapi import FastAPI
from pydantic import BaseModel

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from sentence_transformers import SentenceTransformer, util

import nltk
from nltk.tokenize import sent_tokenize
import random

nltk.download('punkt')

app = FastAPI()

para_tokenizer = AutoTokenizer.from_pretrained("Vamsi/T5_Paraphrase_Paws")
para_model = AutoModelForSeq2SeqLM.from_pretrained("Vamsi/T5_Paraphrase_Paws")

sim_model = SentenceTransformer('all-MiniLM-L6-v2')


class TextInput(BaseModel):
    text: str


def paraphrase(text):
    input_text = "paraphrase: " + text + " </s>"
    encoding = para_tokenizer.encode_plus(input_text, return_tensors="pt")

    outputs = para_model.generate(
        input_ids=encoding['input_ids'],
        attention_mask=encoding['attention_mask'],
        max_length=256,
        num_beams=5,
        num_return_sequences=1,
        temperature=1.5
    )

    return para_tokenizer.decode(outputs[0], skip_special_tokens=True)


def multi_paraphrase(text):
    sentences = sent_tokenize(text)
    new_sentences = []

    for s in sentences:
        p1 = paraphrase(s)
        p2 = paraphrase(p1)
        new_sentences.append(p2)

    return " ".join(new_sentences)


def restructure(text):
    sentences = sent_tokenize(text)
    random.shuffle(sentences)
    return " ".join(sentences)


def expand(text):
    additions = [
        "This idea is widely applied in practical scenarios.",
        "It plays an important role in modern systems.",
        "Understanding this concept helps in solving real-world problems."
    ]
    return text + " " + random.choice(additions)


def similarity(original, new):
    emb1 = sim_model.encode(original, convert_to_tensor=True)
    emb2 = sim_model.encode(new, convert_to_tensor=True)
    return util.cos_sim(emb1, emb2).item()


def humanizer_pipeline(text):
    step1 = multi_paraphrase(text)
    step2 = restructure(step1)
    step3 = expand(step2)

    score = similarity(text, step3)

    return step3, score


@app.post("/humanize")
def humanize_text(input: TextInput):
    output, score = humanizer_pipeline(input.text)

    return {
        "original": input.text,
        "rewritten": output,
        "similarity_score": score
    }
