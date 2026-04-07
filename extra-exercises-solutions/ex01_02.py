# Solution - Extra Exercise 01_02 - Variables / Cinema Ticket

customer_name = "Sarah Connor"
movie_title   = "The Matrix"
hall_number   = 3
seat_number   = "G12"      # text, not a number
ticket_price  = 12.5
is_3d         = True
showtime      = "19:30"

separator = "=" * 28

print(separator)
print("     CINEMA TICKET")
print(separator)
print("Customer :", customer_name)
print("Movie    :", movie_title)
print("Hall     :", hall_number)
print("Seat     :", seat_number)
print("Time     :", showtime)
print("3D       :", is_3d)
print("Price    : $" + str(ticket_price))
print(separator)
