"""
Logging utility for flight reservation system.
Tracks all operations with timestamps for audit trail and performance analysis.
"""

import logging
import os
from datetime import datetime

# Logs directory
LOGS_DIR = "data_store/logs"

# Create logs directory if it doesn't exist
if not os.path.exists(LOGS_DIR):
    os.makedirs(LOGS_DIR)

# Create logger
logger = logging.getLogger("EDD_Airlines")
logger.setLevel(logging.DEBUG)

# File handler - all logs (DEBUG and above)
log_file = os.path.join(LOGS_DIR, f"system_{datetime.now().strftime('%Y-%m-%d')}.log")
file_handler = logging.FileHandler(log_file, encoding='utf-8')
file_handler.setLevel(logging.DEBUG)

# Console handler - info and above only
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# Formatter with timestamp
formatter = logging.Formatter(
    '%(asctime)s | %(levelname)-8s | %(funcName)-20s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Add handlers
logger.addHandler(file_handler)
logger.addHandler(console_handler)


# ============================================================
# HIGH-LEVEL LOGGING FUNCTIONS
# ============================================================

def log_operation(operation_type, operation_id, details, status="SUCCESS"):
    """
    Log a major business operation.
    
    Args:
        operation_type: e.g., "BOOK_RESERVATION", "ADD_FLIGHT", "DELETE_PASSENGER"
        operation_id: e.g., reservation ID, flight number, passenger ID
        details: Dict with operation details
        status: "SUCCESS" or "FAILED"
    """
    msg = f"[{status}] {operation_type} | ID:{operation_id} | {details}"
    if status == "FAILED":
        logger.warning(msg)
    else:
        logger.info(msg)


def log_search(origin, destination, date, result_count, duration_ms):
    """
    Log a search operation with performance metrics.
    
    Args:
        origin: Origin airport
        destination: Destination airport
        date: Flight date
        result_count: Number of results found
        duration_ms: Time taken in milliseconds
    """
    msg = f"SEARCH | {origin}→{destination} on {date} | Results:{result_count} | Time:{duration_ms:.2f}ms"
    logger.info(msg)


def log_sort(sort_type, count, duration_ms):
    """
    Log a sort operation with performance metrics.
    
    Args:
        sort_type: e.g., "COST_DESC", "DATE_ASC", "SEATS_DESC"
        count: Number of items sorted
        duration_ms: Time taken in milliseconds
    """
    msg = f"SORT | Type:{sort_type} | Items:{count} | Time:{duration_ms:.2f}ms"
    logger.info(msg)


def log_validation_error(validation_type, value, reason):
    """
    Log a validation failure.
    
    Args:
        validation_type: e.g., "DATE_FORMAT", "DOUBLE_BOOKING", "DUPLICATE_FLIGHT"
        value: The value that failed validation
        reason: Why it failed
    """
    msg = f"VALIDATION_ERROR | Type:{validation_type} | Value:{value} | Reason:{reason}"
    logger.warning(msg)


def log_data_error(error_type, details):
    """
    Log a data integrity issue.
    
    Args:
        error_type: e.g., "NEGATIVE_SEATS", "ORPHANED_RESERVATION"
        details: Error details
    """
    msg = f"DATA_ERROR | Type:{error_type} | {details}"
    logger.error(msg)


def log_index_operation(operation, key, affected_count):
    """
    Log index operations (add/remove).
    
    Args:
        operation: "ADD_TO_INDEX" or "REMOVE_FROM_INDEX"
        key: The index key (flight number)
        affected_count: Number of affected records
    """
    msg = f"{operation} | Key:{key} | AffectedRecords:{affected_count}"
    logger.debug(msg)


def log_persistence(operation, record_count, duration_ms):
    """
    Log save/load operations.
    
    Args:
        operation: "SAVE_DATA" or "LOAD_DATA"
        record_count: Total records processed
        duration_ms: Time taken in milliseconds
    """
    msg = f"{operation} | Records:{record_count} | Time:{duration_ms:.2f}ms"
    logger.info(msg)


# ============================================================
# SUMMARY LOGGING
# ============================================================

def get_session_summary(flights_count, passengers_count, reservations_count):
    """
    Log session summary at end of program.
    
    Args:
        flights_count: Total flights in system
        passengers_count: Total passengers in system
        reservations_count: Total reservations in system
    """
    logger.info("=" * 80)
    logger.info(f"SESSION SUMMARY | Flights:{flights_count} | Passengers:{passengers_count} | Reservations:{reservations_count}")
    logger.info("=" * 80)


def log_startup():
    """Log system startup."""
    logger.info("=" * 80)
    logger.info("EDD AIRLINES FLIGHT RESERVATION SYSTEM - STARTUP")
    logger.info("=" * 80)


def log_shutdown():
    """Log system shutdown."""
    logger.info("=" * 80)
    logger.info("EDD AIRLINES FLIGHT RESERVATION SYSTEM - SHUTDOWN")
    logger.info("=" * 80)
