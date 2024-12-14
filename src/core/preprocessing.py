from textblob import TextBlob
import nltk
import re
import warnings

def preprocess_text(text):
    """
    Preprocesses the given text using NLP techniques: spell correction, tokenization, and normalization.

    Args:
        text (str): The input text to preprocess.

    Returns:
        list: A list of cleaned and tokenized words.
    """
    print("Preprocessing Started...")
    # Suppress warnings during preprocessing
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        
        # Convert to lowercase
        text = text.lower()

        # Remove unnecessary characters (preserve spaces and letters)
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

        # Spell correction using TextBlob
        corrected_text = str(TextBlob(text).correct())

        # Tokenize using NLTK
        tokens = nltk.word_tokenize(corrected_text)
        
    print("Preprocessing Ended...")
    return tokens
