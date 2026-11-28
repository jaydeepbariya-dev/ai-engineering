import dotenv
import os
from openai import OpenAI
from transformers import pipeline

dotenv.load_dotenv()


class Analyzer:
    def __init__(self):
        self.classifier = pipeline(
            "zero-shot-classification", "typeform/distilbert-base-uncased-mnli"
        )

        self.messages = [
            {
                "role": "system",
                "content": """Classify the sentiment of the text as positive, negative or neutral as per tone and meaning of text""",
            }
        ]

    def sentiment_analysis(self, text):
        labels = ["finance", "health", "entertainment"]
        result = self.classifier(text, candidate_labels=labels)
        return result


def main():
    analyzer = Analyzer()
    user_input = input("Enter Text: ")

    try:
        sentiment = analyzer.sentiment_analysis(user_input)
        print(sentiment)
    finally:
        pass


if __name__ == "__main__":
    main()
