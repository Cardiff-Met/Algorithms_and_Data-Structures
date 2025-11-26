class Reservation:
    def __init__(self, res_id, passenger_id, flight_no):
        self.res_id = res_id
        self.passenger_id = passenger_id
        self.flight_no = flight_no

    def __repr__(self):
        return f"Reservation({self.res_id}, P:{self.passenger_id}, F:{self.flight_no})"
