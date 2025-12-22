from transformers import AutoModelForSequenceClassification, AutoTokenizer
import torch
from django.conf import settings
import os

MODEL_DIR = os.path.join(settings.BASE_DIR, "models")

tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_DIR)
model.eval()

LABELS = ["negative", "neutral", "positive"]

def analyze_sentiment(text: str) -> str:
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=512
    )

    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits
    predicted_class = torch.argmax(logits, dim=1).item()
    return LABELS[predicted_class]
