# Now you can run the test from the project root FuzzyExcerptMatcher:

# python -m unittest src/tests/test_preprocessing.py

import unittest
from ..core.preprocessing import preprocess_text

class TestPreprocessing(unittest.TestCase):
    def test_preprocess_text(self):
        # Sample input
        text = "Hello, World! This is a test. Let's normalize this text..."
        # Expected output
        expected = ["hello", "world", "this", "is", "a", "test", "lets", "normalize", "this", "text"]
        # Assert
        self.assertEqual(preprocess_text(text), expected)

if __name__ == "__main__":
    unittest.main()
