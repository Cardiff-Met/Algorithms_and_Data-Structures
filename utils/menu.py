from models.passenger import Passenger
from models.flight import Flight
from models.reservation import Reservation

from data.passengers import passengers, delete_passenger
from data.flights import flights, delete_flight
from data.reservations import (
    reservations,
    get_reservations_by_passenger, get_reservations_by_flight,
    passenger_has_reservation_on_flight
)

from algorithms.searching import search_flights
from algorithms.indexing import add_to_index
from algorithms.sorting import (
    sort_flights_by_cost, sort_flights_by_date, 
    sort_flights_by_available_seats, sort_reservations_by_date
)

from utils.id_generator import generate_id
from utils.storage import save_data
from utils.validation import (
    validate_date_format, validate_flight_numbers_unique,
    validate_origin_not_destination, validate_seats, validate_cost
)
from utils.logger import (
    log_operation, log_validation_error, log_startup, log_shutdown,
    get_session_summary
)


def main_menu():
    """Main menu loop for flight reservation system."""
    log_startup()
    
    while True:
        print("\n=== EDD AIRLINES FLIGHT RESERVATION SYSTEM ===")
        print("1.  Add Passenger")
        print("2.  Add Flight")
        print("3.  Search Flights")
        print("4.  Book Reservation")
        print("5.  Cancel Reservation")
        print("6.  View Flights (unsorted)")
        print("7.  View Flights by Cost (highest first)")
        print("8.  View Flights by Date (earliest first)")
        print("9.  View Flights by Available Seats")
        print("10. View Reservations for Passenger")
        print("11. View Reservations for Flight")
        print("12. Delete Flight")
        print("13. Delete Passenger")
        print("0.  Exit")

        choice = input("Choose option: ").strip()

        if choice == "1":
            add_passenger()
        elif choice == "2":
            add_flight()
        elif choice == "3":
            search_flights_menu()
        elif choice == "4":
            book_reservation()
        elif choice == "5":
            cancel_reservation()
        elif choice == "6":
            view_all_flights()
        elif choice == "7":
            view_flights_by_cost()
        elif choice == "8":
            view_flights_by_date()
        elif choice == "9":
            view_flights_by_available_seats()
        elif choice == "10":
            view_reservations_by_passenger()
        elif choice == "11":
            view_reservations_by_flight()
        elif choice == "12":
            delete_flight_menu()
        elif choice == "13":
            delete_passenger_menu()
        elif choice == "0":
            log_shutdown()
            get_session_summary(len(flights), len(passengers), len(reservations))
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


def add_passenger():
    """Add a new passenger to the system."""
    name = input("Enter passenger name: ").strip()
    if not name:
        log_validation_error("EMPTY_NAME", "", "Passenger name cannot be empty")
        print("❌ Name cannot be empty!")
        return
    
    pid = generate_id()
    passengers[pid] = Passenger(pid, name)
    log_operation("ADD_PASSENGER", pid, f"Name:{name}", "SUCCESS")
    print(f"✅ Passenger added: {pid} - {name}")
    save_data()


def add_flight():
    """
    Add a new flight with full validation.
    Validates: unique flight number, valid date format, origin != destination,
    positive cost, positive seat count
    """
    flight_no = input("Flight number: ").strip().upper()
    
    # Validate unique flight number
    is_unique, msg = validate_flight_numbers_unique(flights, flight_no)
    if not is_unique:
        log_validation_error("DUPLICATE_FLIGHT", flight_no, msg)
        print(f"❌ {msg}")
        return
    
    origin = input("Origin (airport code): ").strip().upper()
    destination = input("Destination (airport code): ").strip().upper()
    
    # Validate origin != destination
    is_valid, msg = validate_origin_not_destination(origin, destination)
    if not is_valid:
        log_validation_error("INVALID_ROUTE", f"{origin}→{destination}", msg)
        print(f"❌ {msg}")
        return
    
    date = input("Date (YYYY-MM-DD): ").strip()
    
    # Validate date format
    is_valid, msg = validate_date_format(date)
    if not is_valid:
        print(f"❌ {msg}")
        return
    
    try:
        cost = float(input("Cost: "))
        is_valid, msg = validate_cost(cost)
        if not is_valid:
            print(f"❌ {msg}")
            return
        
        seats = int(input("Total seats: "))
        is_valid, msg = validate_seats(seats)
        if not is_valid:
            print(f"❌ {msg}")
            return
    except ValueError:
        log_validation_error("INVALID_INPUT", "cost/seats", "Non-numeric input")
        print("❌ Invalid numeric input!")
        return

    f = Flight(flight_no, origin, destination, date, cost, seats)
    flights[flight_no] = f
    add_to_index(f)
    log_operation("ADD_FLIGHT", flight_no, f"Route:{origin}→{destination}, Date:{date}, Cost:{cost}, Seats:{seats}", "SUCCESS")

    print(f"✅ Flight added: {f}")
    save_data()


def search_flights_menu():
    """Search flights by route and date."""
    origin = input("Origin: ").strip().upper()
    destination = input("Destination: ").strip().upper()
    date = input("Date (YYYY-MM-DD): ").strip()

    results = search_flights(origin, destination, date)
    if not results:
        print("❌ No flights found.")
        return

    print(f"\n✅ Flights found ({len(results)}):")
    for f in results:
        print(f)


def book_reservation():
    """
    Book a reservation with validation.
    Prevents: passenger not found, flight not found, no available seats, double-booking
    """
    pid = input("Passenger ID: ").strip()
    flight_no = input("Flight number: ").strip().upper()

    if pid not in passengers:
        log_operation("BOOK_RESERVATION", "?", f"Passenger:{pid}, Flight:{flight_no}", "FAILED")
        print("❌ Passenger not found!")
        return

    if flight_no not in flights:
        log_operation("BOOK_RESERVATION", "?", f"Passenger:{pid}, Flight:{flight_no}", "FAILED")
        print("❌ Flight not found!")
        return

    # Check for double-booking
    if passenger_has_reservation_on_flight(pid, flight_no):
        log_validation_error("DOUBLE_BOOKING", f"P:{pid},F:{flight_no}", "Passenger already has reservation on this flight")
        print(f"❌ Passenger {pid} already has a reservation on flight {flight_no}!")
        return

    flight = flights[flight_no]
    if not flight.has_available_seat():
        log_operation("BOOK_RESERVATION", "?", f"Passenger:{pid}, Flight:{flight_no}", "FAILED")
        print("❌ Flight is full!")
        return

    res_id = generate_id()
    res = Reservation(res_id, pid, flight_no)
    reservations[res_id] = res
    flight.booked += 1
    log_operation("BOOK_RESERVATION", res_id, f"Passenger:{pid}, Flight:{flight_no}, Cost:{flight.cost}", "SUCCESS")

    print(f"✅ Reservation successful! ID: {res_id}")
    save_data()


def cancel_reservation():
    """
    Cancel a reservation with validation.
    Prevents: over-cancellation (negative seats), reservation not found
    """
    res_id = input("Reservation ID: ").strip()

    if res_id not in reservations:
        log_operation("CANCEL_RESERVATION", res_id, "", "FAILED")
        print("❌ Reservation not found!")
        return

    reservation = reservations[res_id]
    flight = flights[reservation.flight_no]

    # Prevent over-cancellation
    if flight.booked <= 0:
        log_operation("CANCEL_RESERVATION", res_id, f"Passenger:{reservation.passenger_id}, Flight:{flight.flight_no}", "FAILED")
        print("❌ Cannot cancel: booked seats already at 0!")
        return

    flight.booked -= 1
    del reservations[res_id]
    log_operation("CANCEL_RESERVATION", res_id, f"Passenger:{reservation.passenger_id}, Flight:{reservation.flight_no}", "SUCCESS")

    print("✅ Reservation cancelled.")
    save_data()


def view_all_flights():
    """Display all flights (unsorted)."""
    if not flights:
        print("❌ No flights in system.")
        return
    
    print(f"\n✅ All flights ({len(flights)}):")
    for f in flights.values():
        print(f)


def view_flights_by_cost():
    """Display all flights sorted by cost (highest first)."""
    if not flights:
        print("❌ No flights in system.")
        return
    
    sorted_flights = sort_flights_by_cost(list(flights.values()), descending=True)
    print(f"\n✅ Flights by Cost (highest first, {len(sorted_flights)}):")
    for f in sorted_flights:
        print(f)


def view_flights_by_date():
    """Display all flights sorted by date (earliest first)."""
    if not flights:
        print("❌ No flights in system.")
        return
    
    sorted_flights = sort_flights_by_date(list(flights.values()), ascending=True)
    print(f"\n✅ Flights by Date (earliest first, {len(sorted_flights)}):")
    for f in sorted_flights:
        print(f)


def view_flights_by_available_seats():
    """Display all flights sorted by available seats (most available first)."""
    if not flights:
        print("❌ No flights in system.")
        return
    
    sorted_flights = sort_flights_by_available_seats(
        list(flights.values()), descending=True
    )
    print(f"\n✅ Flights by Available Seats (most first, {len(sorted_flights)}):")
    for f in sorted_flights:
        available = f.seats - f.booked
        print(f"{f} | Available: {available}")


def view_reservations_by_passenger():
    """Display all reservations for a specific passenger."""
    pid = input("Passenger ID: ").strip()
    
    if pid not in passengers:
        print("❌ Passenger not found!")
        return
    
    passenger_name = passengers[pid].name
    passenger_reservations = get_reservations_by_passenger(pid)
    
    if not passenger_reservations:
        print(f"❌ Passenger {pid} ({passenger_name}) has no reservations.")
        return
    
    print(f"\n✅ Reservations for {passenger_name} ({pid}): {len(passenger_reservations)}")
    sorted_res = sort_reservations_by_date(passenger_reservations, flights)
    
    for res in sorted_res:
        flight = flights.get(res.flight_no)
        if flight:
            available = flight.seats - flight.booked
            print(f"  - Res ID: {res.res_id} | Flight: {flight.flight_no} | {flight.origin} → {flight.destination} | Date: {flight.date} | Cost: ${flight.cost} | Seats: {flight.booked}/{flight.seats}")


def view_reservations_by_flight():
    """Display all reservations for a specific flight."""
    flight_no = input("Flight number: ").strip().upper()
    
    if flight_no not in flights:
        print("❌ Flight not found!")
        return
    
    flight = flights[flight_no]
    flight_reservations = get_reservations_by_flight(flight_no)
    
    if not flight_reservations:
        print(f"❌ Flight {flight_no} has no reservations.")
        return
    
    print(f"\n✅ Reservations for Flight {flight_no}: {len(flight_reservations)}")
    print(f"   Route: {flight.origin} → {flight.destination} on {flight.date}")
    print(f"   Seats: {flight.booked}/{flight.seats}")
    
    for res in flight_reservations:
        passenger = passengers.get(res.passenger_id)
        if passenger:
            print(f"  - {res} | Passenger: {passenger.name}")


def delete_flight_menu():
    """Delete a flight with cascading reservation cancellation."""
    flight_no = input("Flight number to delete: ").strip().upper()
    
    success, msg = delete_flight(flight_no)
    
    if success:
        log_operation("DELETE_FLIGHT", flight_no, msg, "SUCCESS")
        print(f"✅ {msg}")
        save_data()
    else:
        log_operation("DELETE_FLIGHT", flight_no, msg, "FAILED")
        print(f"❌ {msg}")


def delete_passenger_menu():
    """Delete a passenger with cascading reservation cancellation."""
    pid = input("Passenger ID to delete: ").strip()
    
    success, msg = delete_passenger(pid)
    
    if success:
        log_operation("DELETE_PASSENGER", pid, msg, "SUCCESS")
        print(f"✅ {msg}")
        save_data()
    else:
        log_operation("DELETE_PASSENGER", pid, msg, "FAILED")
        print(f"❌ {msg}")
