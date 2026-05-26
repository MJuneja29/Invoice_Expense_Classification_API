import re

def clean_text(text: str) -> str:
    """
    Cleans and preprocesses the input text for ML modeling.
    
    Args:
        text (str): The raw invoice description.
        
    Returns:
        str: Preprocessed text.
    """
    # Convert text to lowercase
    text = text.lower()
    
    # Remove special characters (keep only alphanumeric and spaces)
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text
