import unittest
from src.core.text_matching import sliding_window_search
from src.core.preprocessing import preprocess_text

class TestFlexibility(unittest.TestCase):
    def setUp(self):
        self.source_text = (
            "Once upon a tim, there was a kindgom far awy where ppl lived in peace and harmony. "
            "They cherished every moent and worked hard for a better future. However, every fairytale "
            "has its challenges, and this kingdom was no exeption. Far across the land, a distant "
            "realm envied the harmony of this kigdom and plotted its downfall. But unity and courage "
            "prevailed. The ppl stood together, and peace was restored. In the end, they lerned "
            "that unity is the greatest strength, evn in the hardest times."
        )

    def test_high_similarity_excerpt_1(self):
        excerpt = "there was a kingdom where people lived in harmony"
        expected_output = (4, 16)  # Token-based indices
        result = sliding_window_search(self.source_text, excerpt, threshold=0.5)
        self.assertNotEqual(result, "No match found")
        _, start_idx, end_idx, _ = result
        self.assertEqual((start_idx, end_idx), expected_output)

    def test_high_similarity_excerpt_2(self):
        excerpt = "unity is the greatest strength even in the hardest times"
        expected_output = (76, 85)  # Updated token-based indices after normalization

        # Print debugging information
        # print("Original Source Text:", self.source_text)
        # print("Original Excerpt:", excerpt)
        # print("Normalized Source Tokens:", preprocess_text(self.source_text))
        # print("Normalized Excerpt Tokens:", preprocess_text(excerpt))

        # Run the sliding window search
        result = sliding_window_search(self.source_text, excerpt, threshold=0.5)

        # Additional debug for the result
        print("Result:", result)

        self.assertNotEqual(result, "No match found")
        _, start_idx, end_idx, _ = result
        self.assertEqual((start_idx, end_idx), expected_output)


    def test_low_similarity_excerpt(self):
        excerpt = "a random unrelated excerpt not found in the text"
        result = sliding_window_search(self.source_text, excerpt, threshold=0.5)
        self.assertEqual(result, "No match found")

if __name__ == "__main__":
    unittest.main()
