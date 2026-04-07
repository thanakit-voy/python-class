# Solution - Extra Exercise 10_02 - f-strings / Sports Leaderboard

race_distance_km = 8.37

p1_name = "Usain Sprint";   p1_seconds = 2535
p2_name = "Maria Runner";   p2_seconds = 2730
p3_name = "David Walker";   p3_seconds = 2885
p4_name = "Lisa Jog";       p4_seconds = 3080
p5_name = "Tom Endurance";  p5_seconds = 3765


def format_time(total_seconds):
    h = total_seconds // 3600
    m = (total_seconds % 3600) // 60
    s = total_seconds % 60
    return f"{h:02d}:{m:02d}:{s:02d}"


def format_pace(total_seconds, distance_km):
    seconds_per_km = total_seconds / distance_km
    mins = int(seconds_per_km) // 60
    secs = int(seconds_per_km) % 60
    return f"{mins}:{secs:02d}"


header = "=" * 48
print(header)
print(f" {'RANK':>4}  {'NAME':<20} {'TIME':<9}  PACE")
print(header)

runners = [
    (1, p1_name, p1_seconds),
    (2, p2_name, p2_seconds),
    (3, p3_name, p3_seconds),
    (4, p4_name, p4_seconds),
    (5, p5_name, p5_seconds),
]

for rank, name, secs in runners:
    time_str = format_time(secs)
    pace_str = format_pace(secs, race_distance_km)
    print(f" {'#' + str(rank):>4}  {name:<20} {time_str:<9}  {pace_str} /km")

print(header)

winner_speed = race_distance_km / (p1_seconds / 3600)
print(f"Race distance  : {race_distance_km} km")
print(f"Winner's speed : {winner_speed:.2f} km/h")
