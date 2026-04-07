# Solution - Extra Exercise 14_01 - Logical Operators / Theme Park

# Guest 1 — Tom
tom_age = 15; tom_height = 145; tom_no_heart_condition = True
tom_is_scared_of_dark = False; tom_accompanied_by_adult = False
tom_has_vip_pass = False; tom_is_banned = False

# Guest 2 — Lily
lily_age = 8; lily_height = 115; lily_no_heart_condition = True
lily_is_scared_of_dark = True; lily_accompanied_by_adult = True
lily_has_vip_pass = False; lily_is_banned = False

for guest, age, height, no_heart, scared_dark, with_adult, vip, banned in [
    ("Tom (age 15, 145cm)",  tom_age,  tom_height,  tom_no_heart_condition,
     tom_is_scared_of_dark,  tom_accompanied_by_adult,  tom_has_vip_pass,  tom_is_banned),
    ("Lily (age 8, 115cm)", lily_age, lily_height, lily_no_heart_condition,
     lily_is_scared_of_dark, lily_accompanied_by_adult, lily_has_vip_pass, lily_is_banned),
]:
    print(f"\n--- Guest: {guest} ---")

    rocket  = height >= 140 and age >= 12 and no_heart
    carousel = age <= 10 or height <= 120
    haunted  = age >= 13 and not scared_dark
    water    = height >= 120 and (age >= 8 or with_adult)
    vip_lounge = vip and (age >= 18 or with_adult)
    any_ride   = not banned

    print(f"  Rocket Coaster   : {rocket}")
    print(f"  Kids Carousel    : {carousel}")
    print(f"  Haunted Mansion  : {haunted}")
    print(f"  Water Slide      : {water}")
    print(f"  VIP Lounge       : {vip_lounge}")
    print(f"  Any Ride         : {any_ride}")

# --- Part B: Logic puzzle (A and B) or (C and not D) ---
print("\n--- Logic Puzzle: (A and B) or (C and not D) ---")
count = 0
for A in [True, False]:
    for B in [True, False]:
        for C in [True, False]:
            for D in [True, False]:
                result = (A and B) or (C and not D)
                if result:
                    print(f"  A={A}, B={B}, C={C}, D={D} → ALLOWED")
                    count += 1
print(f"  Total allowed combinations: {count}")
