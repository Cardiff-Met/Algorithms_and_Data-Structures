# Stores all passenger objects
passengers = {}


def delete_passenger(pid):
    """
    Delete a passenger and handle cascading operations.
    
    Time Complexity: O(r) where r is number of reservations by passenger
    Strategy: Cascade-cancel all reservations when passenger is deleted
    
    Args:
        pid: Passenger ID to delete
        
    Returns:
        (success: bool, message: str)
    """
    if pid not in passengers:
        return False, f"Passenger {pid} not found."
    
    # Import here to avoid circular dependency
    from data.reservations import reservations
    
    # Find all reservations for this passenger
    passenger_reservations = [
        res_id for res_id, res in reservations.items()
        if res.passenger_id == pid
    ]
    
    # Cascade-delete reservations
    for res_id in passenger_reservations:
        del reservations[res_id]
    
    # Delete passenger
    del passengers[pid]
    
    return True, f"Passenger {pid} deleted. Cascaded {len(passenger_reservations)} reservation(s)."

