#program for ticket_booking

class Ticket():
    def __init__(self,tick_id,booking_id,seat_no,price):
        self.tick_id=tick_id
        self.booking_id=booking_id
        self.seat_no=seat_no
        self.price=price
    
    def __str__(self):
        return f"TicketID: {self.tick_id} | BookingID: {self.booking_id} | Seat: {self.seat_no} | Price: ₹{self.price}"