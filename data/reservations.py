# Stores reservation objects
reservations = {}


def get_reservations_by_passenger(pid):
    """
    Get all reservations for a passenger by scanning reservations dict.
    Time Complexity: O(n) where n is total reservations (acceptable for ~15k records)
    
    Args:
        pid: Passenger ID
        
    Returns:
        List of Reservation objects
    """
    return [res for res in reservations.values() if res.passenger_id == pid]


def get_reservations_by_flight(flight_no):
    """
    Get all reservations for a flight by scanning reservations dict.
    Time Complexity: O(n) where n is total reservations (acceptable for ~15k records)
    
    Args:
        flight_no: Flight number
        
    Returns:
        List of Reservation objects
    """
    return [res for res in reservations.values() if res.flight_no == flight_no]


def count_reservations_for_flight(flight_no):
    """
    Count total reservations for a flight.
    Time Complexity: O(n) where n is total reservations
    
    Args:
        flight_no: Flight number
        
    Returns:
        Number of reservations
    """
    return len(get_reservations_by_flight(flight_no))


def passenger_has_reservation_on_flight(pid, flight_no):
    """
    Check if passenger already has a reservation on this flight.
    Time Complexity: O(n) where n is total reservations
    Prevents double-booking.
    
    Args:
        pid: Passenger ID
        flight_no: Flight number
        
    Returns:
        True if passenger has reservation on flight, False otherwise
    """
    for res in reservations.values():
        if res.passenger_id == pid and res.flight_no == flight_no:
            return True
    return False

