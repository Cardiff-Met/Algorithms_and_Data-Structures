from data.flights import flight_index


def add_to_index(flight):
    """
    Add flight to the origin/destination/date index.
    Time Complexity: O(1) average case (dict insertion)
    Space Complexity: O(1) per insertion
    """
    o, d, dt = flight.origin, flight.destination, flight.date

    if o not in flight_index:
        flight_index[o] = {}

    if d not in flight_index[o]:
        flight_index[o][d] = {}

    if dt not in flight_index[o][d]:
        flight_index[o][d][dt] = []

    flight_index[o][d][dt].append(flight.flight_no)


def remove_from_index(flight):
    """
    Remove flight from the origin/destination/date index.
    Time Complexity: O(k) where k is number of flights on that route/date
    Ensures data integrity when flights are deleted.
    """
    o, d, dt = flight.origin, flight.destination, flight.date

    if o in flight_index and d in flight_index[o] and dt in flight_index[o][d]:
        try:
            flight_index[o][d][dt].remove(flight.flight_no)
            
            # Clean up empty nested structures to prevent memory bloat
            if not flight_index[o][d][dt]:
                del flight_index[o][d][dt]
            if not flight_index[o][d]:
                del flight_index[o][d]
            if not flight_index[o]:
                del flight_index[o]
        except ValueError:
            # Flight not in index (shouldn't happen, but handle gracefully)
            pass


def search_by_route(origin, destination, date):
    """
    Search flights by route and date using index.
    Time Complexity: O(1) average case for lookup + O(k) to retrieve k flights
    Space Complexity: O(k) for result list
    """
    if origin not in flight_index:
        return []
    if destination not in flight_index[origin]:
        return []
    if date not in flight_index[origin][destination]:
        return []
    return flight_index[origin][destination][date][:]
