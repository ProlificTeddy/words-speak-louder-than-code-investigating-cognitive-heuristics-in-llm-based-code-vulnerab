import torch
import numpy as np
from transformers import AutoModelForSequenceClassification, AutoTokenizer

class CognitiveHeuristicFramework:
    def __init__(self, model_name):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)

    def preprocess(self, code_snippet, context):
        """
        Preprocess the code snippet and context into a format suitable for the model.
        """
        combined_input = f"{context}\n\n{code_snippet}"
        inputs = self.tokenizer(combined_input, return_tensors="pt", truncation=True, padding=True)
        return inputs

    def predict_vulnerability(self, inputs):
        """
        Predict whether the code snippet is vulnerable or safe.
        """
        with torch.no_grad():
            outputs = self.model(**inputs)
            logits = outputs.logits
            probabilities = torch.softmax(logits, dim=-1)
            prediction = torch.argmax(probabilities, dim=-1).item()
        return prediction, probabilities

    def evaluate_heuristics(self, code_snippet, contexts):
        """
        Evaluate the impact of different cognitive heuristics on vulnerability detection.
        """
        results = {}
        for heuristic, context in contexts.items():
            inputs = self.preprocess(code_snippet, context)
            prediction, probabilities = self.predict_vulnerability(inputs)
            results[heuristic] = {
                "prediction": "vulnerable" if prediction == 1 else "safe",
                "probabilities": probabilities.tolist()
            }
        return results

if __name__ == '__main__':
    # Dummy data for demonstration
    code_snippet = """
    def authenticate(user, password):
        if user == 'admin' and password == '12345':
            return True
        return False
    """
    
    contexts = {
        "neutral": "Analyze the following code for vulnerabilities.",
        "halo_effect": "This code was written by a renowned security expert.",
        "framing_effect": "Detect vulnerabilities that could lead to catastrophic consequences.",
        "anchoring_effect": "Previous analysis suggests this code is safe."
    }

    # Initialize the framework with a pre-trained model
    model_name = "distilbert-base-uncased"  # Replace with a model fine-tuned for vulnerability detection
    framework = CognitiveHeuristicFramework(model_name)

    # Evaluate the impact of cognitive heuristics
    results = framework.evaluate_heuristics(code_snippet, contexts)

    # Print results
    for heuristic, result in results.items():
        print(f"Heuristic: {heuristic}")
        print(f"Prediction: {result['prediction']}")
        print(f"Probabilities: {result['probabilities']}")
        print()