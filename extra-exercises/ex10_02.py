# Extra Exercise 10_02 - f-strings
# Topic: f-strings
# Scenario: Sports Leaderboard
# ==============================
#
# A sports app displays a formatted leaderboard for a running race.
#
# Task:
#   Using f-strings, print a leaderboard that looks exactly like this:
#
#   ════════════════════════════════════════════════
#    RANK  NAME                 TIME      PACE
#   ════════════════════════════════════════════════
#    #1    Usain Sprint        00:42:15   5:03 /km
#    #2    Maria Runner        00:45:30   5:26 /km
#    #3    David Walker        00:48:05   5:44 /km
#    #4    Lisa Jog            00:51:20   6:07 /km
#    #5    Tom Endurance       01:02:45   7:29 /km
#   ════════════════════════════════════════════════
#   Race distance : 8.37 km
#   Winner's speed: 11.89 km/h
#
# Formatting requirements:
#   - Rank column: right-aligned in 5 chars
#   - Name column: left-aligned in 20 chars
#   - Time: formatted as MM:SS or HH:MM:SS (stored as total seconds below)
#     Hint: minutes = total_seconds // 60, seconds = total_seconds % 60
#           f"{hours:02d}:{minutes:02d}:{seconds:02d}"  → :02d pads to 2 digits
#   - Pace per km: minutes_per_km and leftover seconds
#   - Winner's speed: distance / (time_in_seconds / 3600), rounded to 2 dp
#
# Hint:
#   - f"{value:<20}"  left-aligns in 20 chars
#   - f"{value:>5}"   right-aligns in 5 chars
#   - f"{value:02d}"  pads integer with leading zeros to width 2

race_distance_km = 8.37

p1_name = "Usain Sprint";   p1_seconds = 2535   # 42m 15s
p2_name = "Maria Runner";   p2_seconds = 2730   # 45m 30s
p3_name = "David Walker";   p3_seconds = 2885   # 48m 05s
p4_name = "Lisa Jog";       p4_seconds = 3080   # 51m 20s
p5_name = "Tom Endurance";  p5_seconds = 3765   # 62m 45s

# Write your f-string leaderboard here:
