from user import User
from flight import Flight
from booking import Booking
from ticket import Ticket

from db_service import save_user, save_flight, save_booking, save_ticket


# -------- Create User --------
u1 = User(2,"indu","indubalasaran@gmail.com",8807440280)

# Save to DB
save_user(u1)


# -------- Create Flight --------
f1 = Flight(101, "AI202", "Chennai", "Delhi", "10:30 AM", 2)

# Save to DB
save_flight(f1)


# -------- Display Details --------
print("\nUser Details:")
print(u1)

print("\nFlight Details:")
print(f1)


# -------- Create Booking --------
b1 = Booking(5001, u1, f1, "2026-04-30", "pending")

# Confirm Booking
b1.confirm_booking()

# Save Booking
save_booking(b1)


# -------- Generate Ticket --------
if b1.status == "confirmed":
    t1 = Ticket(9001, b1.booking_id, "A1", 5000)

    # Save Ticket
    save_ticket(t1)

    print("\nTicket Generated:")
    print(t1)
else:
    print("\nBooking Failed. No Ticket Generated.")


# -------- Final Booking Details --------
print("\nBooking Details:")
print(b1)