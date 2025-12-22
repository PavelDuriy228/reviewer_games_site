from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

# Загрузи модель и токенизатор (скачается автоматически при первом запуске)
model_name = "sismetanin/rubert-ru-sentiment-rureviews"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

# Функция для анализа отзыва
def analyze_sentiment(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True, max_length=512)
    with torch.no_grad():
        outputs = model(**inputs)
    logits = outputs.logits
    predicted_class = torch.argmax(logits, dim=1).item()
    labels = ["negative", "neutral", "positive"]  # Лейблы модели (проверь в model card на HF, если нужно)
    return labels[predicted_class]

# Пример
review = "Игра супер, графика на высоте, но баги раздражают."
result = analyze_sentiment(review)
print(f"Отзыв: {review}\nНастроение: {result}")