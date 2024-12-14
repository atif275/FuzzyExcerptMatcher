# Run the tests to confirm both methods work as expected from the root of project.

# python -m unittest src/tests/test_scoring.py

import unittest
from ..core.scoring import calculate_similarity

class TestScoring(unittest.TestCase):
    def test_sequence_matcher_similarity(self):
        text1 = "there was a kingdom where people lived in harmony"
        text2 = "there was a kingdom where people lived in harmony"
        similarity = calculate_similarity(text1, text2, method="sequence_matcher")
        self.assertAlmostEqual(similarity, 1.0, places=2)

        text3 = "there was a realm where people lived in peace"
        similarity = calculate_similarity(text1, text3, method="sequence_matcher")
        self.assertGreater(similarity, 0.7)

        text4 = "unrelated text with no similarity"
        similarity = calculate_similarity(text1, text4, method="sequence_matcher")
        self.assertLess(similarity, 0.3)

    def test_levenshtein_similarity(self):
        text1 = "there was a kingdom where people lived in harmony"
        text2 = "there was a kingdom where people lived in harmony"
        similarity = calculate_similarity(text1, text2, method="levenshtein")
        self.assertAlmostEqual(similarity, 1.0, places=2)

        text3 = "there was a realm where people lived in peace"
        text4 = "xyz123, completely random gibberish unrelated!"       
        similarity = calculate_similarity(text1, text3, method="levenshtein")
        self.assertGreater(similarity, 0.7)

        text4 = "unrelated text with no similarity"
        similarity = calculate_similarity(text1, text4, method="levenshtein")
        self.assertLess(similarity, 0.3)

if __name__ == "__main__":
    unittest.main()
