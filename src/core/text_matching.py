from .preprocessing import preprocess_text
from .scoring import calculate_similarity

def sliding_window_search(source_text, excerpt, window_size=None, step_size=1, method="sequence_matcher", threshold=0.5, preprocessed=0):
    """
    Perform a sliding window search to locate the closest match for the excerpt within the source text.

    Args:
        source_text (str): The source text to search in.
        excerpt (str): The excerpt to match.
        window_size (int): The size of the window (defaults to the length of the excerpt).
        step_size (int): The number of words to shift the window at each step.
        method (str): The similarity scoring method ("sequence_matcher" or "levenshtein").
        threshold (float): The minimum similarity score required to accept a match.
        preprocessed (int): If 1, assumes source_text is already preprocessed.

    Returns:
        tuple or str: A tuple (best_match, start_idx, end_idx, best_score) or "No match found".
    """
    # Preprocess both texts
    if preprocessed == 0:
        source_tokens = preprocess_text(source_text)
        excerpt_tokens = preprocess_text(excerpt)
    elif preprocessed == 1:
        source_tokens = source_text
        excerpt_tokens = preprocess_text(excerpt)

    # Debugging: Print tokenized texts
    print("Source Tokens:", source_tokens[:50])  # First 50 tokens
    print("Excerpt Tokens:", excerpt_tokens)

    # Default window size
    if window_size is None:
        window_size = len(excerpt_tokens)

    best_score = 0
    best_match = None
    best_start_idx = None
    best_end_idx = None

    for i in range(0, len(source_tokens) - window_size + 1, step_size):
        window_tokens = source_tokens[i:i + window_size]
        window_text = " ".join(window_tokens)

        # Compare the window to the excerpt
        score = calculate_similarity(window_text, " ".join(excerpt_tokens), method=method)
        print(f"Window ({i}-{i + window_size}): {window_text}, Score: {score}")  # Debugging

        if score > best_score:
            best_score = score
            best_match = window_text
            best_start_idx = i
            best_end_idx = i + window_size

    # Check threshold before returning the result
    if best_score >= threshold:
        return best_match, best_start_idx, best_end_idx - 1, best_score
    else:
        return "No match found"

    # if preprocessed == 0:
    # # Preprocess both source_text and excerpt
    #     source_tokens = preprocess_text(source_text)
    #     excerpt_tokens = preprocess_text(excerpt)
    # elif preprocessed == 1:
    #     # Use source_text as-is and preprocess only the excerpt
    #     source_tokens = source_text
    #     excerpt_tokens = preprocess_text(excerpt)


    # # print("Source Tokens:", source_tokens)
    # # print("Excerpt Tokens:", excerpt_tokens)


    # # Default window size
    # if window_size is None:
    #     window_size = len(excerpt_tokens)

    # best_score = 0
    # best_match = None
    # best_start_idx = None
    # best_end_idx = None

    # for i in range(0, len(source_tokens) - window_size + 1, step_size):
    #     for j in range(window_size, len(source_tokens) - i + 1):
    #         window_tokens = source_tokens[i:i + j]
    #         window_text = " ".join(window_tokens)

    #         # Compare the window to the excerpt
    #         score = calculate_similarity(window_text, " ".join(excerpt_tokens), method=method)
    #         # Debugging: Print window details and score
    #         # print(f"Window Tokens ({i}-{i+j}): {window_tokens}")
    #         # print(f"Score: {score}")
            
    #         if score > best_score:
    #             best_score = score
    #             best_match = window_text
    #             best_start_idx = i
    #             best_end_idx = i + j

    # # Extract the highest-matching subset from best_match
    # if best_match:
    #     excerpt_text = " ".join(excerpt_tokens)
    #     refined_match = " ".join(
    #         token for token in best_match.split() if token in excerpt_text
    #     )
    #     if refined_match:
    #         best_match = refined_match

    # # Check threshold before returning the result
    # if best_score >= threshold:
    #     return best_match, best_start_idx, best_end_idx - 1, best_score
    # else:
    #     return "No match found"
