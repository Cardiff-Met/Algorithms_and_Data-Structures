# Sorting algorithms for flights

def sort_flights_by_cost(flight_list, descending=True):
    """O(n log n) using Timsort"""
    return sorted(flight_list, key=lambda f: f.cost, reverse=descending)


def sort_flights_by_date(flight_list):
    """O(n log n)"""
    return sorted(flight_list, key=lambda f: f.date)
