import os
import joblib
import warnings
from typing import Tuple, List, Dict
from app.utils.preprocess import clean_text

class ExpenseClassifierPredictor:
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self._load_artifacts()

    def _load_artifacts(self):
        """Loads the trained model and vectorizer from disk."""
        base_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(base_dir, 'model.pkl')
        vectorizer_path = os.path.join(base_dir, 'vectorizer.pkl')
        
        if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
            warnings.warn("Model artifacts not found. Please run the training script first.")
            return

        self.model = joblib.load(model_path)
        self.vectorizer = joblib.load(vectorizer_path)

    def predict(self, text: str) -> Tuple[str, float]:
        """
        Predicts the expense category for a given text.
        
        Args:
            text (str): The raw invoice description.
            
        Returns:
            Tuple[str, float]: Predicted category and confidence score (rounded to 2 decimals).
        """
        if self.model is None or self.vectorizer is None:
            raise RuntimeError("Model is not loaded.")
            
        cleaned_text = clean_text(text)
        
        # Transform text
        text_vec = self.vectorizer.transform([cleaned_text])
        
        # Predict category and probabilities
        category = self.model.predict(text_vec)[0]
        
        # Get confidence score
        probabilities = self.model.predict_proba(text_vec)[0]
        class_index = list(self.model.classes_).index(category)
        confidence = float(probabilities[class_index])
        
        return category, round(confidence, 2)
        
    def predict_batch(self, texts: List[str]) -> List[Dict[str, any]]:
        """
        Predicts categories for a batch of texts.
        """
        results = []
        for text in texts:
            try:
                category, confidence = self.predict(text)
                results.append({"text": text, "category": category, "confidence": confidence})
            except Exception as e:
                results.append({"text": text, "error": str(e)})
        return results

# Singleton instance
predictor = ExpenseClassifierPredictor()
