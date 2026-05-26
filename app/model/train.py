import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import sys

# Ensure app is in path to import utils
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app.utils.preprocess import clean_text

def train_model():
    print("Training model...")
    
    # Paths
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    data_path = os.path.join(base_dir, 'data', 'invoices.csv')
    model_dir = os.path.join(base_dir, 'app', 'model')
    
    # Load dataset
    try:
        df = pd.read_csv(data_path)
        print("Dataset loaded successfully.")
    except FileNotFoundError:
        print(f"Error: Dataset not found at {data_path}")
        return

    # Print category distribution
    print("\nCategory distribution:")
    category_counts = df['category'].value_counts()
    for cat, count in category_counts.items():
        print(f"{cat}: {count}")
    print()

    # Preprocess text
    df['clean_text'] = df['text'].apply(clean_text)

    # Split train/test data
    X_train, X_test, y_train, y_test = train_test_split(
        df['clean_text'], 
        df['category'], 
        test_size=0.2, 
        random_state=42, 
        stratify=df['category']
    )
    
    print(f"Train set size: {len(X_train)}")
    print(f"Test set size: {len(X_test)}\n")

    # Create TF-IDF vectorizer
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        stop_words='english',
        max_features=5000,
        sublinear_tf=True
    )
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # Train Logistic Regression classifier
    clf = LogisticRegression(
        random_state=42, 
        max_iter=2000,
        class_weight='balanced'
    )
    clf.fit(X_train_vec, y_train)

    # Evaluate model
    y_pred = clf.predict(X_test_vec)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Model Accuracy: {accuracy * 100:.1f}%\n")
    print("Classification Report:")
    print(classification_report(y_test, y_pred))

    print("\nSample Predictions from Test Set:")
    print("-" * 50)
    original_texts = df.loc[X_test.index, 'text']
    for i in range(min(5, len(y_test))):
        text = original_texts.iloc[i]
        actual = y_test.iloc[i]
        predicted = y_pred[i]
        
        probabilities = clf.predict_proba(X_test_vec[i])[0]
        class_index = list(clf.classes_).index(predicted)
        confidence = probabilities[class_index]
        
        print(f"Invoice:   '{text}'")
        print(f"Actual:    {actual}")
        print(f"Predicted: {predicted} (Confidence: {confidence:.2f})")
        if actual == predicted:
            print("Result:    [CORRECT]")
        else:
            print("Result:    [INCORRECT]")
        print("-" * 50)

    # Save trained artifacts
    os.makedirs(model_dir, exist_ok=True)
    model_path = os.path.join(model_dir, 'model.pkl')
    vectorizer_path = os.path.join(model_dir, 'vectorizer.pkl')
    
    joblib.dump(clf, model_path)
    joblib.dump(vectorizer, vectorizer_path)

    print("Training completed successfully.")
    print(f"Model saved to app/model/model.pkl")
    print(f"Vectorizer saved to app/model/vectorizer.pkl")

if __name__ == "__main__":
    train_model()
