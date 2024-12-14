import unittest
from src.core.text_matching import sliding_window_search
from src.core.preprocessing import preprocess_text

class TestStarWars(unittest.TestCase):
    def setUp(self):
        # Load processed Star Wars text
        with open("data/processed/Star Wars/Star Wars_2024-11-19_23-06-05_Wikipedia.txt", "r") as file:
            self.source_text = file.read()

    def test_excerpt_1(self):
        excerpt = "Star Wars is an American epic space opera media franchise created by George Lucas."
        print("Running Test: test_excerpt_1")
        
        result = sliding_window_search(
            self.source_text, 
            excerpt, 
            step_size=1,  # Smaller step size
            method="sequence_matcher", 
            threshold=0.5,  # Lower threshold
            preprocessed=1
        )
        
        # Debugging information
        print("Result:", result)
        
        # Assertions
        self.assertNotEqual(result, "No match found")
        if result != "No match found":
            _, start_idx, end_idx, score = result
            self.assertGreater(score, 0.5)

    # def test_excerpt_2(self):
    #     excerpt = "The original 1977 film quickly became a worldwide pop culture phenomenon."
    #     expected_output = (30, 46)  # Example token indices (replace with actual values after testing)
    #     result = sliding_window_search(self.source_text, excerpt, threshold=0.7)
    #     self.assertNotEqual(result, "No match found")
    #     _, start_idx, end_idx, score = result
    #     print(f"Test Excerpt 2: {result}")
    #     self.assertEqual((start_idx, end_idx), expected_output)

    # def test_excerpt_3(self):
    #     excerpt = "Lightsabers are plasma blades used by Jedi and Sith in Star Wars."
    #     expected_output = (80, 94)  # Example token indices (replace with actual values after testing)
    #     result = sliding_window_search(self.source_text, excerpt, threshold=0.7)
    #     self.assertNotEqual(result, "No match found")
    #     _, start_idx, end_idx, score = result
    #     print(f"Test Excerpt 3: {result}")
    #     self.assertEqual((start_idx, end_idx), expected_output)

    # def test_excerpt_4(self):
    #     excerpt = "The Force is described as an energy field created by all living things."
    #     expected_output = (100, 118)  # Example token indices (replace with actual values after testing)
    #     result = sliding_window_search(self.source_text, excerpt, threshold=0.7)
    #     self.assertNotEqual(result, "No match found")
    #     _, start_idx, end_idx, score = result
    #     print(f"Test Excerpt 4: {result}")
    #     self.assertEqual((start_idx, end_idx), expected_output)

    # def test_excerpt_5(self):
    #     excerpt = "Star Wars depicts a galaxy with planets, aliens, and advanced technology."
    #     expected_output = (150, 170)  # Example token indices (replace with actual values after testing)
    #     result = sliding_window_search(self.source_text, excerpt, threshold=0.7)
    #     self.assertNotEqual(result, "No match found")
    #     _, start_idx, end_idx, score = result
    #     print(f"Test Excerpt 5: {result}")
    #     self.assertEqual((start_idx, end_idx), expected_output)

if __name__ == "__main__":
    unittest.main()
