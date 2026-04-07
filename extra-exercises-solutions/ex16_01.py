# Solution - Extra Exercise 16_01 - Tuple / GPS Coordinates

from collections import namedtuple

# --- Part A: Basic tuple operations ---
landmarks = [
    ("Bangkok",  13.7563,  100.5018),
    ("Tokyo",    35.6762,  139.6503),
    ("New York", 40.7128,  -74.0060),
    ("London",   51.5074,   -0.1278),
    ("Sydney",  -33.8688,  151.2093),
]

# 2. Third landmark (index 2)
print("Third landmark:", landmarks[2][0], landmarks[2][1], landmarks[2][2])

# 3. Try to change — TypeError: 'tuple' object does not support item assignment
# landmarks[0][1] = 0   # TypeError: 'tuple' object does not support item assignment

# 4. Unpack first landmark
name, lat, lon = landmarks[0]
print(f"Unpacked: name={name}, lat={lat}, lon={lon}")

# 5. Count
print("Number of landmarks:", len(landmarks))

# --- Part B: Distance calculation ---
def approx_distance(coord1, coord2):
    lat1, lon1 = coord1[1], coord1[2]
    lat2, lon2 = coord2[1], coord2[2]
    distance = ((lat2 - lat1)**2 + (lon2 - lon1)**2) ** 0.5 * 111
    return round(distance, 1)

bangkok = landmarks[0]
tokyo   = landmarks[1]
print(f"Approx distance Bangkok-Tokyo: {approx_distance(bangkok, tokyo)} km")

# --- Part C: Sort by latitude (southernmost first) ---
sorted_landmarks = sorted(landmarks, key=lambda x: x[1])
print("\nSorted by latitude (south to north):")
for lm in sorted_landmarks:
    print(f"  {lm[0]:<12} lat={lm[1]}")

# --- Part D: Named tuple ---
Location = namedtuple("Location", ["name", "lat", "lon"])
bkk = Location("Bangkok", 13.7563, 100.5018)
print(f"\nNamedTuple — name: {bkk.name}, lat: {bkk.lat}, lon: {bkk.lon}")
