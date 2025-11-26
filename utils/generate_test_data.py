import random
from datetime import datetime, timedelta

from models.passenger import Passenger
from models.flight import Flight
from models.reservation import Reservation

from data.passengers import passengers
from data.flights import flights
from data.reservations import reservations
from algorithms.indexing import add_to_index
from utils.id_generator import generate_id


# ----------------------------------------------------------
# CONFIG
# ----------------------------------------------------------

NUM_PASSENGERS = 175000
NUM_FLIGHTS = 2000
NUM_RESERVATIONS = 15000

CITIES = [
    "London", "Paris", "New York", "Tokyo", "Dubai",
    "Toronto", "Berlin", "Madrid", "Rome", "Sydney",
    "Bangkok", "Los Angeles", "Chicago", "Hong Kong",
    "Johannesburg", "Doha", "Beijing"
]


# ----------------------------------------------------------
# GENERATE PASSENGERS
# ----------------------------------------------------------

def generate_passengers():
    print("Generating passengers...")

    for _ in range(NUM_PASSENGERS):
        pid = generate_id()
        name = f"Passenger_{pid}"
        passengers[pid] = Passenger(pid, name)

    print(f"Generated {len(passengers)} passengers.")


# ----------------------------------------------------------
# GENERATE FLIGHTS
# ----------------------------------------------------------

def random_date():
    start = datetime.now()
    end = start + timedelta(days=365)

    delta = end - start
    rand_days = random.randrange(delta.days)
    return (start + timedelta(days=rand_days)).strftime("%Y-%m-%d")


def generate_flights():
    print("Generating flights...")

    for i in range(NUM_FLIGHTS):
        origin = random.choice(CITIES)
        destination = random.choice([c for c in CITIES if c != origin])
        date = random_date()
        cost = random.randint(50, 2000)
        seats = random.randint(100, 350)

        flight_no = f"ED{i:04d}"

        f = Flight(flight_no, origin, destination, date, cost, seats)
        flights[flight_no] = f
        add_to_index(f)

    print(f"Generated {len(flights)} flights.")


# ----------------------------------------------------------
# GENERATE RESERVATIONS
# ----------------------------------------------------------

def generate_reservations():
    print("Generating reservations...")

    flight_keys = list(flights.keys())
    passenger_keys = list(passengers.keys())

    count = 0
    while count < NUM_RESERVATIONS:
        pid = random.choice(passenger_keys)
        flight_no = random.choice(flight_keys)

        flight = flights[flight_no]
        if flight.booked < flight.seats:
            res_id = generate_id()
            reservations[res_id] = Reservation(res_id, pid, flight_no)
            flight.booked += 1
            count += 1

    print(f"Generated {len(reservations)} reservations.")


# ----------------------------------------------------------
# MAIN FUNCTION
# ----------------------------------------------------------

def generate_all():
    generate_passengers()
    generate_flights()
    generate_reservations()
    print("\n=== Test Data Generation Complete ===")

from utils.storage import save_data

if __name__ == "__main__":
    generate_all()
    save_data()
