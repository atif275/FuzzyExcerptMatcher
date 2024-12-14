from difflib import SequenceMatcher
from rapidfuzz.distance import Levenshtein

# Define available similarity methods
SIMILARITY_METHODS = {"sequence_matcher", "levenshtein"}

def calculate_similarity(text1, text2, method="sequence_matcher"):
    """
    Calculates the similarity score between two texts using the specified method.

    Args:
        text1 (str): The first text to compare.
        text2 (str): The second text to compare.
        method (str): The similarity method to use ("sequence_matcher" or "levenshtein").

    Returns:
        float: A similarity score between 0.0 and 1.0 (higher is more similar).
    """
    if method == "sequence_matcher":
        # Use SequenceMatcher to calculate similarity
        return SequenceMatcher(None, text1, text2).ratio()
    elif method == "levenshtein":
        # Use Levenshtein to calculate similarity
        max_len = max(len(text1), len(text2))
        distance = Levenshtein.distance(text1, text2)
        # Normalize the similarity score to be between 0 and 1
        return 1 - (distance / max_len)
    else:
        raise ValueError(f"Invalid method: {method}. Choose from {SIMILARITY_METHODS}")
