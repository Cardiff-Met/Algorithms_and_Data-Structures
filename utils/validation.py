"""
Data validation utilities for flight reservation system.
Ensures data integrity and prevents invalid states.
"""

from datetime import datetime
from utils.logger import log_validation_error


def validate_date_format(date_str, fmt="%Y-%m-%d"):
    """
    Validate date string is in correct format.
    
    Time Complexity: O(1)
    
    Args:
        date_str: Date string to validate
        fmt: Expected format (default YYYY-MM-DD)
        
    Returns:
        (is_valid: bool, message: str)
    """
    try:
        datetime.strptime(date_str, fmt)
        return True, "Date format valid"
    except ValueError:
        log_validation_error("DATE_FORMAT", date_str, f"Expected format {fmt}")
        return False, f"Invalid date format. Expected {fmt}"


def validate_flight_numbers_unique(flights_dict, new_flight_no):
    """
    Ensure flight numbers are unique.
    
    Time Complexity: O(1) dict lookup
    
    Args:
        flights_dict: Existing flights dictionary
        new_flight_no: New flight number to check
        
    Returns:
        (is_unique: bool, message: str)
    """
    if new_flight_no in flights_dict:
        log_validation_error("DUPLICATE_FLIGHT", new_flight_no, "Flight number already exists")
        return False, f"Flight {new_flight_no} already exists!"
    return True, "Flight number unique"


def validate_origin_not_destination(origin, destination):
    """
    Prevent flights with same origin and destination.
    
    Time Complexity: O(1)
    
    Args:
        origin: Origin airport code
        destination: Destination airport code
        
    Returns:
        (is_valid: bool, message: str)
    """
    if origin.strip().upper() == destination.strip().upper():
        log_validation_error("INVALID_ROUTE", f"{origin}→{destination}", "Origin and destination are the same")
        return False, "Origin and destination cannot be the same!"
    return True, "Route is valid"


def validate_seats(total_seats, booked=0):
    """
    Validate seat counts are logical.
    
    Time Complexity: O(1)
    
    Args:
        total_seats: Total seats on flight
        booked: Currently booked seats
        
    Returns:
        (is_valid: bool, message: str)
    """
    if total_seats <= 0:
        log_validation_error("INVALID_SEATS", total_seats, "Total seats must be positive")
        return False, "Total seats must be positive"
    if booked < 0:
        log_validation_error("NEGATIVE_BOOKED", booked, "Booked seats cannot be negative")
        return False, "Booked seats cannot be negative"
    if booked > total_seats:
        log_validation_error("OVERBOOKING", f"{booked}/{total_seats}", "Booked exceeds total")
        return False, f"Booked ({booked}) cannot exceed total ({total_seats})"
    return True, "Seat counts valid"


def validate_cost(cost):
    """
    Validate cost is positive.
    
    Time Complexity: O(1)
    
    Args:
        cost: Flight cost
        
    Returns:
        (is_valid: bool, message: str)
    """
    try:
        cost_float = float(cost)
        if cost_float <= 0:
            log_validation_error("INVALID_COST", cost, "Cost must be positive")
            return False, "Cost must be positive"
        return True, "Cost valid"
    except (ValueError, TypeError):
        log_validation_error("INVALID_COST", cost, "Cost is not a valid number")
        return False, "Cost must be a valid number"

