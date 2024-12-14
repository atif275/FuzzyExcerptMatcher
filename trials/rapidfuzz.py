from rapidfuzz import fuzz
from rapidfuzz import process

# Example strings
string1 = "Hello, world!"
string2 = "Hello world"

# Simple ratio between two strings (fuzzy match score)
score = fuzz.ratio(string1, string2)
print(f"Fuzzy match score: {score}")

# More advanced: matching a string to a list of options
choices = ["Hello, world!", "Hi there!", "Greetings, earthling."]
best_match = process.extractOne("Hello world", choices)

print(f"Best match: {best_match}")
