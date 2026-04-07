# Solution - Extra Exercise 15_01 - List / Music Playlist

import random

playlist = ["Blinding Lights", "Shape of You", "Levitating",
            "Watermelon Sugar", "Stay", "Peaches", "Good 4 U"]

# 1. Total songs
print("Total songs:", len(playlist))

# 2. First and last
print("First:", playlist[0])
print("Last :", playlist[-1])

# 3. Slice index 2–4
print("Index 2-4:", playlist[2:5])

# 4. Append
playlist.append("Bohemian Rhapsody")
print("After append:", playlist)

# 5. Insert at index 2
playlist.insert(2, "Hotel California")
print("After insert:", playlist)

# 6. Remove "Shape of You"
playlist.remove("Shape of You")
print("After remove:", playlist)

# 7. Sort alphabetically
playlist.sort()
print("Sorted:", playlist)

# 8. Reverse (without modifying original)
print("Reversed:", playlist[::-1])

# 9. Index of "Blinding Lights"
print("Index of Blinding Lights:", playlist.index("Blinding Lights"))

# 10. Is "Stairway to Heaven" in the list?
print("Stairway to Heaven in list:", "Stairway to Heaven" in playlist)

# 11. Count songs starting with "B"
b_songs = 0
for song in playlist:
    if song[0] == "B":
        b_songs += 1
print("Songs starting with B:", b_songs)

# 12. Top 3 from sorted list
top3 = playlist[:3]
print("Top 3:", top3)

# --- Bonus ---
# 13. User input
new_song = input("\nAdd a song: ")
playlist.append(new_song)
print(f"Updated count: {len(playlist)} songs")

# 14. Shuffle a copy
copy = playlist[:]
random.shuffle(copy)
print("Shuffled:", copy)
