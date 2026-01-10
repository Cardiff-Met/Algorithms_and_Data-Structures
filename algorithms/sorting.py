# Sorting algorithms for flights
import time
from utils.logger import log_sort


def sort_flights_by_cost(flight_list, descending=True):
    """
    Sort flights by cost using Python's Timsort (hybrid merge/insertion sort).
    Time Complexity: O(n log n) average and worst case
    Space Complexity: O(n) for sorted copy
    
    Args:
        flight_list: List of Flight objects
        descending: If True, highest cost first; if False, lowest cost first
    
    Returns:
        New sorted list
    """
    start_time = time.perf_counter()
    result = sorted(flight_list, key=lambda f: f.cost, reverse=descending)
    duration_ms = (time.perf_counter() - start_time) * 1000
    
    sort_type = "COST_DESC" if descending else "COST_ASC"
    log_sort(sort_type, len(flight_list), duration_ms)
    
    return result


def sort_flights_by_date(flight_list, ascending=True):
    """
    Sort flights by date chronologically.
    Time Complexity: O(n log n) 
    Space Complexity: O(n)
    
    Args:
        flight_list: List of Flight objects
        ascending: If True, earliest date first
    
    Returns:
        New sorted list
    """
    start_time = time.perf_counter()
    result = sorted(flight_list, key=lambda f: f.date, reverse=not ascending)
    duration_ms = (time.perf_counter() - start_time) * 1000
    
    sort_type = "DATE_ASC" if ascending else "DATE_DESC"
    log_sort(sort_type, len(flight_list), duration_ms)
    
    return result


def sort_flights_by_available_seats(flight_list, descending=True):
    """
    Sort flights by number of available seats.
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    
    Args:
        flight_list: List of Flight objects
        descending: If True, most available seats first
    
    Returns:
        New sorted list
    """
    start_time = time.perf_counter()
    result = sorted(
        flight_list, 
        key=lambda f: (f.seats - f.booked), 
        reverse=descending
    )
    duration_ms = (time.perf_counter() - start_time) * 1000
    
    sort_type = "SEATS_DESC" if descending else "SEATS_ASC"
    log_sort(sort_type, len(flight_list), duration_ms)
    
    return result


def sort_reservations_by_date(reservation_list, flights_dict):
    """
    Sort reservations by their flight's date (earliest first).
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    
    Args:
        reservation_list: List of Reservation objects
        flights_dict: Dict of flight_no -> Flight for lookup
    
    Returns:
        New sorted list, or original list if lookup fails
    """
    start_time = time.perf_counter()
    try:
        result = sorted(
            reservation_list,
            key=lambda r: flights_dict.get(r.flight_no).date 
                          if r.flight_no in flights_dict else ""
        )
    except Exception:
        result = reservation_list
    
    duration_ms = (time.perf_counter() - start_time) * 1000
    log_sort("RES_DATE_ASC", len(reservation_list), duration_ms)
    
    return result

