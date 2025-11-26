from data.flights import flight_index


def add_to_index(flight):
    """Add flight to the origin/destination/date index. O(1)."""
    o, d, dt = flight.origin, flight.destination, flight.date

    if o not in flight_index:
        flight_index[o] = {}

    if d not in flight_index[o]:
        flight_index[o][d] = {}

    if dt not in flight_index[o][d]:
        flight_index[o][d][dt] = []

    flight_index[o][d][dt].append(flight.flight_no)
