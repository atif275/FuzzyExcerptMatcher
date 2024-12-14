# import unittest
# from src.core.text_matching import sliding_window_search

# class TestTextMatching(unittest.TestCase):
#     def test_sliding_window_search(self):
#         source_text = "Once upon a time, there was a kingdom far away where people lived in peace and harmony."
#         excerpt = "there was a kingdom where people lived in harmony"

#         # Perform the search
#         best_match, start_idx, end_idx, best_score = sliding_window_search(source_text, excerpt)

#         # Assert that the match includes the excerpt
#         self.assertTrue(
#             " ".join(excerpt.split()) in best_match,
#             f"Expected excerpt '{excerpt}' not found in best match '{best_match}'."
#         )

#         self.assertGreater(best_score, 0.8)


# if __name__ == "__main__":
#     unittest.main()

import unittest
from src.core.text_matching import sliding_window_search

class TestTextMatching(unittest.TestCase):
    def test_sliding_window_search_high_similarity(self):
        source_text = "Once upon a time, there was a kingdom far away where people lived in peace and harmony."
        excerpt = "there was a kingdom where people lived in harmony"
        result = sliding_window_search(source_text, excerpt, threshold=0.8)
        self.assertIsInstance(result, tuple)  # Ensure a match is found
        self.assertGreaterEqual(result[3], 0.8)  # Ensure the score meets the threshold

    def test_sliding_window_search_low_similarity(self):
        source_text = "Once upon a time, there was a kingdom far away where people lived in peace and harmony."
        low_similarity_excerpt = "random unrelated text with no connection"
        result = sliding_window_search(source_text, low_similarity_excerpt, threshold=0.8)
        self.assertEqual(result, "No match found")  # Ensure fallback works for low similarity

if __name__ == "__main__":
    unittest.main()

