#program for flight
class Flight():
    def __init__(self,flight_id,flight_no,source,destination,time,seat_avai):
        self.flight_id=flight_id
        self.flight_no=flight_no
        self.source=source
        self.destination=destination
        self.time=time
        self.seat_avai=seat_avai
        
    def __str__(self):
        return f"{self.flight_no} | {self.source} → {self.destination} | {self.time} | Seats: {self.seat_avai}"