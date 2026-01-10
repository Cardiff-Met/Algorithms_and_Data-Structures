# Logging System Documentation

## Overview
A comprehensive logging system has been integrated into the EDD Airlines Flight Reservation System to track all operations, provide audit trails, and enable performance analysis.

## Logging Architecture

### Log Files
Logs are automatically created in `data_store/logs/` directory with daily rotation:
- **Filename:** `system_YYYY-MM-DD.log`
- **Format:** `[TIMESTAMP] | [LEVEL] | [FUNCTION] | [MESSAGE]`
- **Example:** `2026-01-10 14:35:22 | INFO     | book_reservation | [SUCCESS] BOOK_RESERVATION | ID:R001 | Passenger:P001, Flight:ED0001, Cost:49.99`

### Log Levels
- **DEBUG:** Index operations, detailed internal operations
- **INFO:** Business operations (ADD, BOOK, CANCEL, DELETE, SEARCH)
- **WARNING:** Validation failures, double-booking attempts, duplicate entries
- **ERROR:** Data integrity issues (negative seats, over-cancellation)

### Dual Output
1. **Console:** INFO and above (user-facing feedback)
2. **File:** DEBUG and above (complete audit trail)

---

## Logged Operations

### Business Operations (INFO level)

#### 1. Add Passenger
```
[SUCCESS] ADD_PASSENGER | ID:P001 | Name:John Smith
```

#### 2. Add Flight
```
[SUCCESS] ADD_FLIGHT | ID:ED0001 | Route:London→Paris, Date:2026-01-15, Cost:49.99, Seats:180
```

#### 3. Book Reservation
```
[SUCCESS] BOOK_RESERVATION | ID:R001 | Passenger:P001, Flight:ED0001, Cost:49.99
```
**Failed booking:**
```
[FAILED] BOOK_RESERVATION | ID:? | Passenger:P001, Flight:ED0001
```

#### 4. Cancel Reservation
```
[SUCCESS] CANCEL_RESERVATION | ID:R001 | Passenger:P001, Flight:ED0001
```

#### 5. Delete Flight
```
[SUCCESS] DELETE_FLIGHT | ID:ED0001 | Flight ED0001 deleted. Cascaded 5 reservation(s).
```

#### 6. Delete Passenger
```
[SUCCESS] DELETE_PASSENGER | ID:P001 | Passenger P001 deleted. Cascaded 3 reservation(s).
```

### Validation Operations (WARNING level)

#### Date Format Validation
```
VALIDATION_ERROR | Type:DATE_FORMAT | Value:2026-13-40 | Reason:Expected format %Y-%m-%d
```

#### Duplicate Flight Number
```
VALIDATION_ERROR | Type:DUPLICATE_FLIGHT | Value:ED0001 | Reason:Flight number already exists
```

#### Invalid Route
```
VALIDATION_ERROR | Type:INVALID_ROUTE | Value:London→London | Reason:Origin and destination are the same
```

#### Double-Booking Prevention
```
VALIDATION_ERROR | Type:DOUBLE_BOOKING | Value:P:P001,F:ED0001 | Reason:Passenger already has reservation on this flight
```

#### Invalid Seats
```
VALIDATION_ERROR | Type:INVALID_SEATS | Value:-5 | Reason:Total seats must be positive
```

#### Invalid Cost
```
VALIDATION_ERROR | Type:INVALID_COST | Value:abc | Reason:Cost is not a valid number
```

### Search Operations (INFO level)

Performance metrics included:
```
SEARCH | London→Paris on 2026-01-15 | Results:3 | Time:0.15ms
```

### Sort Operations (INFO level)

Performance metrics included:
```
SORT | Type:COST_DESC | Items:150 | Time:2.34ms
SORT | Type:DATE_ASC | Items:150 | Time:2.12ms
SORT | Type:SEATS_DESC | Items:150 | Time:2.08ms
SORT | Type:RES_DATE_ASC | Items:5 | Time:0.08ms
```

### Data Persistence Operations (INFO level)

```
SAVE_DATA | Records:250 | Time:3.45ms
LOAD_DATA | Records:250 | Time:5.21ms
```

### Index Operations (DEBUG level)

```
ADD_TO_INDEX | Key:ED0001 | AffectedRecords:1
REMOVE_FROM_INDEX | Key:ED0001 | AffectedRecords:1
```

### System Lifecycle (INFO level)

```
================================================================================
EDD AIRLINES FLIGHT RESERVATION SYSTEM - STARTUP
================================================================================
...
================================================================================
EDD AIRLINES FLIGHT RESERVATION SYSTEM - SHUTDOWN
================================================================================
SESSION SUMMARY | Flights:150 | Passengers:200 | Reservations:300
```

---

## Usage Examples

### Example Log Session

```
2026-01-10 14:30:00 | INFO     | log_startup            | ================================================================================
2026-01-10 14:30:00 | INFO     | log_startup            | EDD AIRLINES FLIGHT RESERVATION SYSTEM - STARTUP
2026-01-10 14:30:00 | INFO     | log_startup            | ================================================================================
2026-01-10 14:30:00 | INFO     | load_data              | LOAD_DATA | Records:250 | Time:4.32ms
2026-01-10 14:30:05 | INFO     | add_flight             | [SUCCESS] ADD_FLIGHT | ID:ED0001 | Route:LHR→CDG, Date:2026-01-15, Cost:99.99, Seats:180
2026-01-10 14:30:10 | INFO     | add_passenger          | [SUCCESS] ADD_PASSENGER | ID:P001 | Name:Alice Johnson
2026-01-10 14:30:15 | INFO     | search_flights         | SEARCH | LHR→CDG on 2026-01-15 | Results:1 | Time:0.23ms
2026-01-10 14:30:20 | INFO     | book_reservation       | [SUCCESS] BOOK_RESERVATION | ID:R001 | Passenger:P001, Flight:ED0001, Cost:99.99
2026-01-10 14:30:25 | WARNING  | validation.py          | VALIDATION_ERROR | Type:DOUBLE_BOOKING | Value:P:P001,F:ED0001 | Reason:Passenger already has reservation on this flight
2026-01-10 14:30:30 | INFO     | sort_flights_by_cost   | SORT | Type:COST_DESC | Items:150 | Time:2.15ms
2026-01-10 14:30:35 | INFO     | save_data              | SAVE_DATA | Records:251 | Time:3.21ms
2026-01-10 14:30:40 | INFO     | log_shutdown           | ================================================================================
2026-01-10 14:30:40 | INFO     | log_shutdown           | EDD AIRLINES FLIGHT RESERVATION SYSTEM - SHUTDOWN
2026-01-10 14:30:40 | INFO     | log_shutdown           | ================================================================================
2026-01-10 14:30:40 | INFO     | main_menu              | SESSION SUMMARY | Flights:150 | Passengers:200 | Reservations:300
```

---

## Performance Benchmarking

### Analyzing Search Performance
Search logs include execution time, enabling performance analysis:
```
SEARCH | London→Paris on 2026-01-15 | Results:3 | Time:0.15ms
```
- **O(1) indexed search:** Typically < 1ms
- Shows index effectiveness vs naive O(n) approach

### Analyzing Sort Performance
Sort logs show algorithm timing:
```
SORT | Type:COST_DESC | Items:150 | Time:2.34ms
SORT | Type:DATE_ASC | Items:150 | Time:2.12ms
```
- **Timsort O(n log n):** Scales well with data size
- Early-stage data: < 5ms
- Large datasets: linear growth confirms O(n log n)

### Analyzing Persistence Performance
```
SAVE_DATA | Records:250 | Time:3.45ms
LOAD_DATA | Records:250 | Time:5.21ms
```
- Shows JSON I/O performance
- Can identify when switching to database is needed

---

## Log Analysis Queries

### Finding All Failed Operations
```bash
grep "FAILED" system_2026-01-10.log
```

### Counting Bookings
```bash
grep "BOOK_RESERVATION | \[SUCCESS\]" system_2026-01-10.log | wc -l
```

### Finding Validation Errors
```bash
grep "VALIDATION_ERROR" system_2026-01-10.log
```

### Double-Booking Attempts
```bash
grep "DOUBLE_BOOKING" system_2026-01-10.log
```

### Performance Analysis
```bash
grep "SORT\|SEARCH" system_2026-01-10.log
# Shows all sorting and searching operations with timings
```

### Session Summary
```bash
grep "SESSION SUMMARY" system_2026-01-10.log
```

---

## Code Integration Points

### Core Logger Module
- **File:** `utils/logger.py`
- **Functions:**
  - `log_operation()` - Log business operations
  - `log_search()` - Log search with performance metrics
  - `log_sort()` - Log sort with performance metrics
  - `log_validation_error()` - Log validation failures
  - `log_data_error()` - Log data integrity issues
  - `log_persistence()` - Log load/save operations

### Integration Points

1. **algorithms/searching.py**
   - Logs all searches with timing
   - Shows index effectiveness

2. **algorithms/sorting.py**
   - Logs all sorts with timing
   - Demonstrates O(n log n) complexity

3. **utils/menu.py**
   - Logs all user operations
   - Logs validation failures
   - Startup/shutdown logging

4. **utils/validation.py**
   - Logs validation errors with reasons
   - Helps identify data quality issues

5. **utils/storage.py**
   - Logs load/save performance
   - Shows persistence timing

---

## Benefits for Your Report

### 1. Evidence of Algorithm Implementation
Logs prove sorting/searching is actually called:
```
SEARCH | London→Paris on 2026-01-15 | Results:3 | Time:0.15ms
SORT | Type:COST_DESC | Items:150 | Time:2.34ms
```

### 2. Performance Metrics
Real timing data shows algorithm efficiency:
- Search typically < 1ms (proves O(1) index)
- Sort scales with n log n (proves Timsort)

### 3. Validation Logging
Demonstrates data integrity checks:
```
VALIDATION_ERROR | Type:DOUBLE_BOOKING | ...
VALIDATION_ERROR | Type:DUPLICATE_FLIGHT | ...
```

### 4. Audit Trail
Complete history of all operations for examiner review:
- Who booked what, when
- When validations failed and why
- How system handled edge cases

### 5. Data Quality Evidence
Logs show system prevents invalid states:
- No negative seats
- No double-bookings
- No invalid dates
- No circular routes

---

## Example Log File Output

A typical session creates `data_store/logs/system_2026-01-10.log`:

```
2026-01-10 14:30:00 | INFO     | log_startup            | ================================================================================
2026-01-10 14:30:00 | INFO     | log_startup            | EDD AIRLINES FLIGHT RESERVATION SYSTEM - STARTUP
2026-01-10 14:30:00 | INFO     | log_startup            | ================================================================================
2026-01-10 14:30:01 | INFO     | load_data              | LOAD_DATA | Records:0 | Time:0.89ms
2026-01-10 14:30:05 | INFO     | add_flight             | [SUCCESS] ADD_FLIGHT | ID:BA100 | Route:LON→PAR, Date:2026-02-01, Cost:129.99, Seats:200
2026-01-10 14:30:08 | INFO     | add_flight             | [SUCCESS] ADD_FLIGHT | ID:AF200 | Route:LON→PAR, Date:2026-02-01, Cost:119.99, Seats:150
2026-01-10 14:30:12 | INFO     | add_passenger          | [SUCCESS] ADD_PASSENGER | ID:P001 | Name:John Smith
2026-01-10 14:30:15 | INFO     | add_passenger          | [SUCCESS] ADD_PASSENGER | ID:P002 | Name:Jane Doe
2026-01-10 14:30:18 | INFO     | search_flights         | SEARCH | LON→PAR on 2026-02-01 | Results:2 | Time:0.18ms
2026-01-10 14:30:20 | INFO     | sort_flights_by_cost   | SORT | Type:COST_DESC | Items:2 | Time:0.12ms
2026-01-10 14:30:23 | INFO     | book_reservation       | [SUCCESS] BOOK_RESERVATION | ID:R001 | Passenger:P001, Flight:BA100, Cost:129.99
2026-01-10 14:30:26 | WARNING  | validation.py          | VALIDATION_ERROR | Type:DOUBLE_BOOKING | Value:P:P001,F:BA100 | Reason:Passenger already has reservation on this flight
2026-01-10 14:30:28 | INFO     | book_reservation       | [SUCCESS] BOOK_RESERVATION | ID:R002 | Passenger:P002, Flight:AF200, Cost:119.99
2026-01-10 14:30:31 | INFO     | cancel_reservation     | [SUCCESS] CANCEL_RESERVATION | ID:R001 | Passenger:P001, Flight:BA100
2026-01-10 14:30:34 | INFO     | sort_flights_by_date   | SORT | Type:DATE_ASC | Items:2 | Time:0.10ms
2026-01-10 14:30:36 | INFO     | save_data              | SAVE_DATA | Records:5 | Time:2.34ms
2026-01-10 14:30:38 | INFO     | log_shutdown           | ================================================================================
2026-01-10 14:30:38 | INFO     | log_shutdown           | EDD AIRLINES FLIGHT RESERVATION SYSTEM - SHUTDOWN
2026-01-10 14:30:38 | INFO     | log_shutdown           | ================================================================================
2026-01-10 14:30:38 | INFO     | main_menu              | SESSION SUMMARY | Flights:2 | Passengers:2 | Reservations:1
```

This log file demonstrates:
- ✅ System startup/shutdown
- ✅ Data loading/saving with timing
- ✅ Flight management (create flights)
- ✅ Passenger management (create passengers)
- ✅ Search functionality with performance metrics
- ✅ Sorting algorithms with O(n log n) timing
- ✅ Booking functionality
- ✅ Double-booking prevention (validation error caught)
- ✅ Cancellation functionality
- ✅ Data integrity maintenance

---

## Practical Usage

### View Today's Logs
```bash
cat data_store/logs/system_2026-01-10.log
```

### View Recent Activities
```bash
tail -50 data_store/logs/system_2026-01-10.log
```

### Extract All Searches
```bash
grep "SEARCH" data_store/logs/system_2026-01-10.log
```

### Extract All Bookings
```bash
grep "BOOK_RESERVATION.*SUCCESS" data_store/logs/system_2026-01-10.log
```

### Performance Summary
```bash
grep "SORT\|SEARCH\|SAVE\|LOAD" data_store/logs/system_2026-01-10.log | tail -20
```

---

## Summary

The logging system provides:
1. **Complete audit trail** of all operations
2. **Performance metrics** for algorithm analysis
3. **Validation evidence** showing data integrity
4. **Concrete proof** of algorithm implementation
5. **Professional documentation** for your report
