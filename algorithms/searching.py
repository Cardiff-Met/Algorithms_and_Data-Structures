from data.flights import flights, flight_index
from data.passengers import passengers
from data.reservations import reservations


def search_flights(origin, destination, date):
    """O(1) access using index, O(k) to list results."""
    try:
        flight_nums = flight_index[origin][destination][date]
        return [flights[f] for f in flight_nums]
    except KeyError:
        return []


def search_passenger(pid):
    """O(1) hash lookup"""
    return passengers.get(pid, None)


def search_reservation(res_id):
    """O(1) hash lookup"""
    return reservations.get(res_id, None)
