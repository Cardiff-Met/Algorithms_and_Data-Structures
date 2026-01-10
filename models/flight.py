class Flight:
    def __init__(self, flight_no, origin, destination, date, cost, seats):
        self.flight_no = flight_no
        self.origin = origin
        self.destination = destination
        self.date = date
        self.cost = cost
        self.seats = seats
        self.booked = 0

    def has_available_seat(self):
        return self.booked < self.seats

    def __repr__(self):
        return (f"Flight({self.flight_no}, {self.origin} → {self.destination}, "
                f"{self.date}, cost={self.cost}, seats={self.booked}/{self.seats})")
