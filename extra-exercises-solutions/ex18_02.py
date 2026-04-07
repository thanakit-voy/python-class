# Solution - Extra Exercise 18_02 - Dictionary / Word Frequency Counter

text = """
Python is a high-level programming language known for its simplicity and readability.
Python emphasizes code readability and allows programmers to express concepts in fewer
lines of code than languages like C++ or Java. Python supports multiple programming
paradigms including procedural object-oriented and functional programming. Python is
widely used in web development data science artificial intelligence and automation.
The Python community is known for being welcoming and supportive of beginners.
"""

# --- Part A ---
# 1. Split into words
words = text.lower().split()

# 2. Build frequency dictionary
freq = {}
for word in words:
    clean = word.strip(".,!?;:'\"()+")
    if clean:
        freq[clean] = freq.get(clean, 0) + 1

# 3. Top 5 most frequent words
top5 = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:5]
print("Top 5 words:")
for word, count in top5:
    print(f"  '{word}': {count}")

# --- Part B ---
# 4. Total word count
print(f"\nTotal words   : {len(words)}")

# 5. Unique word count
print(f"Unique words  : {len(freq)}")

# 6. Average word length
avg_len = sum(len(w) for w in words) / len(words)
print(f"Avg word len  : {avg_len:.2f}")

# 7. Longest word
longest = max(words, key=len)
print(f"Longest word  : '{longest}' ({len(longest)} chars)")

# 8. User search
search = input("\nSearch for a word: ").lower().strip()
print(f"'{search}' appears: {freq.get(search, 0)} time(s)")

# --- Part C ---
letter_freq = {}
for ch in text.lower():
    if ch.isalpha():
        letter_freq[ch] = letter_freq.get(ch, 0) + 1

most_common_letter = max(letter_freq, key=letter_freq.get)
print(f"\nMost common letter: '{most_common_letter}' ({letter_freq[most_common_letter]} times)")
