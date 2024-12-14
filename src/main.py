from core.text_matching import sliding_window_search

if __name__ == "__main__":
    
    source_text = "Once upon a time, there was a kingdom far away where people lived in peace and harmony."
    excerpt = "there was a kingdom where people lived in harmony"

    result = sliding_window_search(source_text, excerpt, method="sequence_matcher", threshold=0.8)
    print("Result (High Similarity):")
    if result == "No match found":
        print("\nNo match found.")
    else:
        best_match, start_idx, end_idx, best_score = result
        print("\nBest Match Found!")
        print(f"Match: {best_match}")
        print(f"Start Index: {start_idx}")
        print(f"End Index: {end_idx}")
        print(f"Similarity Score: {best_score:.2f}")

    # Case 2: Low Similarity
    low_similarity_excerpt = "random unrelated text with no connection"
    result = sliding_window_search(source_text, low_similarity_excerpt, method="sequence_matcher", threshold=0.8)
    print("Result (Low Similarity):")
    if result == "No match found":
        print("\nNo match found.")
    else:
        best_match, start_idx, end_idx, best_score = result
        print("\nBest Match Found!")
        print(f"Match: {best_match}")
        print(f"Start Index: {start_idx}")
        print(f"End Index: {end_idx}")
        print(f"Similarity Score: {best_score:.2f}")
