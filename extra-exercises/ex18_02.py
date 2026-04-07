# Extra Exercise 18_02 - Dictionary
# Topic: Dictionary
# Scenario: Word Frequency Counter
# ===================================
#
# Text analysis is one of the most common real-world uses of dictionaries.
# Build a word frequency counter from scratch.
#
# Task:
#   Part A — Count word frequencies:
#     1. Split the paragraph below into a list of words.
#        Hint: text.lower().split()  — lowercase first so "The" == "the"
#
#     2. Loop through the words and build a frequency dictionary:
#        {"the": 5, "quick": 2, ...}
#        Hint: use .get(word, 0) + 1 pattern.
#
#     3. Print the top 5 most frequent words.
#        Hint: sorted(freq.items(), key=lambda x: x[1], reverse=True)[:5]
#
#   Part B — Text statistics:
#     4. Total word count (including duplicates).
#     5. Unique word count (how many different words).
#     6. Average word length (sum of all word lengths / total words).
#     7. Longest word in the text.
#     8. A word entered by the user: how many times does it appear?
#
#   Part C — Letter frequency:
#     9. Build a second dict counting how many times each LETTER appears
#        (ignore spaces and punctuation).
#        Which letter appears most often?
#
# Hint:
#   - text.lower().split() splits on spaces and lowercases everything.
#   - To remove punctuation from a word: word.strip(".,!?;:'\"")
#   - freq[word] = freq.get(word, 0) + 1  is the key pattern for counting.

text = """
Python is a high-level programming language known for its simplicity and readability.
Python emphasizes code readability and allows programmers to express concepts in fewer
lines of code than languages like C++ or Java. Python supports multiple programming
paradigms including procedural object-oriented and functional programming. Python is
widely used in web development data science artificial intelligence and automation.
The Python community is known for being welcoming and supportive of beginners.
"""

# Write your solutions here:
