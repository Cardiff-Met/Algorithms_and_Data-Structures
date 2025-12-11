from models.passenger import Passenger
from models.flight import Flight
from models.reservation import Reservation

from data.passengers import passengers
from data.flights import flights
from data.reservations import reservations

from algorithms.searching import search_flights
from algorithms.indexing import add_to_index

from utils.id_generator import generate_id
from utils.storage import save_data


def main_menu():
    while True:
        print("\n=== EDD AIRLINES FLIGHT RESERVATION SYSTEM ===")
        print("1. Add Passenger")
        print("2. Add Flight")
        print("3. Search Flights")
        print("4. Book Reservation")
        print("5. Cancel Reservation")
        print("6. View All Flights")
        print("0. Exit")

        choice = input("Choose option: ")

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
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


def add_passenger():
    name = input("Enter passenger name: ")
    pid = generate_id()
    passengers[pid] = Passenger(pid, name)
    print(f"Passenger added: {pid} - {name}")
    save_data()


def add_flight():
    flight_no = input("Flight number: ")
    origin = input("Origin: ")
    destination = input("Destination: ")
    date = input("Date (YYYY-MM-DD): ")
    cost = float(input("Cost: "))
    seats = int(input("Total seats: "))

    f = Flight(flight_no, origin, destination, date, cost, seats)
    flights[flight_no] = f
    add_to_index(f)

    print(f"Flight added: {f}")
    save_data()


def search_flights_menu():
    origin = input("Origin: ")
    destination = input("Destination: ")
    date = input("Date (YYYY-MM-DD): ")

    results = search_flights(origin, destination, date)
    if not results:
        print("No flights found.")
        return

    print("Flights found:")
    for f in results:
        print(f)


def book_reservation():
    pid = input("Passenger ID: ")
    flight_no = input("Flight number: ")

    if pid not in passengers:
        print("Passenger not found!")
        return

    if flight_no not in flights:
        print("Flight not found!")
        return

    flight = flights[flight_no]
    if not flight.has_available_seat():
        print("Flight is full!")
        return

    res_id = generate_id()
    reservations[res_id] = Reservation(res_id, pid, flight_no)
    flight.booked += 1

    print(f"Reservation successful! ID: {res_id}")
    save_data()


def cancel_reservation():
    res_id = input("Reservation ID: ")

    if res_id not in reservations:
        print("Reservation not found!")
        return

    reservation = reservations[res_id]
    flight = flights[reservation.flight_no]

    flight.booked -= 1
    del reservations[res_id]

    print("Reservation cancelled.")
    save_data()


def view_all_flights():
    print("\nAll flights:")
    for f in flights.values():
        print(f)
