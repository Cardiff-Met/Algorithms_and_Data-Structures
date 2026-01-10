# Stores all flight objects
flights = {}

# Search index: origin → destination → date → [flight numbers]
# Time Complexity: O(1) lookup + O(k) retrieval for k flights on route
flight_index = {}


def delete_flight(flight_no):
    """
    Delete a flight and handle cascading operations.
    
    Time Complexity: O(r) where r is number of reservations on flight
    Strategy: Cascade-cancel all reservations when flight is deleted
    
    Args:
        flight_no: Flight number to delete
        
    Returns:
        (success: bool, message: str)
    """
    if flight_no not in flights:
        return False, f"Flight {flight_no} not found."
    
    flight = flights[flight_no]
    
    # Import here to avoid circular dependency
    from data.reservations import reservations
    from algorithms.indexing import remove_from_index
    
    # Find all reservations for this flight
    flight_reservations = [
        res_id for res_id, res in reservations.items()
        if res.flight_no == flight_no
    ]
    
    # Cascade-delete reservations
    for res_id in flight_reservations:
        del reservations[res_id]
    
    # Remove from index
    remove_from_index(flight)
    
    # Delete from flights dictionary
    del flights[flight_no]
    
    return True, f"Flight {flight_no} deleted. Cascaded {len(flight_reservations)} reservation(s)."

