import os
import pandas as pd
import joblib
from sklearn.metrics import accuracy_score, classification_report
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from app.utils.preprocess import clean_text

def evaluate_unseen():
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    data_path = os.path.join(base_dir, 'data', 'unseen_invoices.csv')
    model_path = os.path.join(base_dir, 'app', 'model', 'model.pkl')
    vectorizer_path = os.path.join(base_dir, 'app', 'model', 'vectorizer.pkl')

    if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
        print("Error: Model artifacts not found. Train the model first.")
        return

    # Load artifacts
    clf = joblib.load(model_path)
    vectorizer = joblib.load(vectorizer_path)

    # Load unseen dataset
    df = pd.read_csv(data_path)
    print(f"Loaded {len(df)} unseen examples for evaluation.\n")

    # Preprocess and vectorize
    df['clean_text'] = df['text'].apply(clean_text)
    X_vec = vectorizer.transform(df['clean_text'])
    y_true = df['category']

    # Predict
    y_pred = clf.predict(X_vec)
    probabilities = clf.predict_proba(X_vec)

    # Evaluate
    accuracy = accuracy_score(y_true, y_pred)
    print(f"Unseen Dataset Accuracy: {accuracy * 100:.1f}%\n")
    print("Classification Report:")
    print(classification_report(y_true, y_pred))

    print("\nDetailed Predictions & Confidence Scores:")
    print("-" * 60)
    for i in range(len(df)):
        text = df['text'].iloc[i]
        actual = y_true.iloc[i]
        pred = y_pred[i]
        
        class_index = list(clf.classes_).index(pred)
        confidence = probabilities[i][class_index]
        
        result_marker = "[CORRECT]" if actual == pred else "[INCORRECT]"
        
        print(f"Text:      {text}")
        print(f"Actual:    {actual}")
        print(f"Predicted: {pred} (Confidence: {confidence:.2f})")
        print(f"Result:    {result_marker}")
        print("-" * 60)

if __name__ == "__main__":
    evaluate_unseen()
