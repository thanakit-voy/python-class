# Extra Exercise 16_01 - Tuple
# Topic: Tuple
# Scenario: GPS & Map Coordinates
# ==================================
#
# Mapping apps store coordinates as tuples because location data should
# never be accidentally changed once set.
#
# Task:
#   Part A — Basic tuple operations:
#     1. Create a tuple for each location: (name, latitude, longitude)
#        Include at least 4 famous landmarks.
#     2. Print the name and coordinates of the 3rd landmark.
#     3. Try to change a coordinate. What error do you get? Write it as a comment.
#     4. Unpack the first landmark tuple into three separate variables.
#     5. Print how many landmarks you have.
#
#   Part B — Distance calculation (simplified, no math module):
#     6. Given two coordinate tuples, calculate an approximate distance using:
#        distance = sqrt((lat2-lat1)² + (lon2-lon1)²) × 111  (km per degree)
#        Use ** 0.5 instead of math.sqrt  (x**0.5 = square root of x)
#
#   Part C — Sorting landmarks by latitude:
#     7. Create a list of your landmark tuples.
#        Sort them by latitude (southernmost first).
#        Hint: sorted(landmarks, key=lambda x: x[1])
#
#   Part D — Named tuple (bonus):
#     8. from collections import namedtuple
#        Location = namedtuple("Location", ["name", "lat", "lon"])
#        Create a Location object and access its fields by name: loc.lat

# Example landmarks to get you started (add your own!):
# Bangkok: (13.7563, 100.5018)
# Tokyo: (35.6762, 139.6503)
# New York: (40.7128, -74.0060)
# London: (51.5074, -0.1278)

# Write your solutions here:
