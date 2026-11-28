import dotenv
from transformers import pipeline


# Load environment variables from the .env file.
# (Not required for this example because we are not using an API key.)
dotenv.load_dotenv()


class Analyzer:
    def __init__(self):
        # Load a pre-trained DistilBERT model for zero-shot classification.
        # Zero-shot means we can provide our own labels without training
        # the model specifically on those categories.
        self.classifier = pipeline(
            "zero-shot-classification", model="typeform/distilbert-base-uncased-mnli"
        )

    def classify_text(self, text):
        # These are the categories we want the model to choose from.
        candidate_labels = ["finance", "health", "entertainment"]

        # The model analyzes the input text and assigns scores
        # to each candidate category.
        result = self.classifier(text, candidate_labels=candidate_labels)

        # Return the predicted labels and their confidence scores.
        return result


def main():
    # Create an Analyzer object and load the model.
    analyzer = Analyzer()

    # Get text from the user.
    user_input = input("Enter text: ").strip()

    # Avoid sending empty text to the model.
    if not user_input:
        print("Please enter some text.")
        return

    # Classify the text and display the result.
    result = analyzer.classify_text(user_input)
    print(result)


# Run the program only when this file is executed directly.
if __name__ == "__main__":
    main()
