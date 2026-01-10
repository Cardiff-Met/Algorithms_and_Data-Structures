import time
from data.flights import flights, flight_index
from data.passengers import passengers
from data.reservations import reservations
from utils.logger import log_search


def search_flights(origin, destination, date):
    """
    Search flights by route and date using index.
    Time Complexity: O(1) access using index, O(k) to list results.
    """
    start_time = time.perf_counter()
    
    try:
        flight_nums = flight_index[origin][destination][date]
        results = [flights[f] for f in flight_nums]
    except KeyError:
        results = []
    
    duration_ms = (time.perf_counter() - start_time) * 1000
    log_search(origin, destination, date, len(results), duration_ms)
    
    return results


def search_passenger(pid):
    """O(1) hash lookup"""
    return passengers.get(pid, None)


def search_reservation(res_id):
    """O(1) hash lookup"""
    return reservations.get(res_id, None)
