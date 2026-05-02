#program for booking!

class Booking():
    def __init__(self,booking_id,user,flight,booking_date,status):
        self.booking_id=booking_id
        self.user=user
        self.flight=flight
        self.booking_date=booking_date
        self.status=status
    
    def confirm_booking(self):
        if self.flight.seat_avai >0:
            self.flight.seat_avai-=1
            self.status="confirmed"
        else:
            self.status="canceled"
    
    def __str__(self):
        return f"BookingID: {self.booking_id} | {self.user} | {self.flight} | Date: {self.booking_date} | Status: {self.status}"
        