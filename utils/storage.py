import json
import os

from data.passengers import passengers
from data.flights import flights, flight_index
from data.reservations import reservations

from models.passenger import Passenger
from models.flight import Flight
from models.reservation import Reservation


DATA_DIR = "data_store"

FILES = {
    "passengers": f"{DATA_DIR}/passengers.json",
    "flights": f"{DATA_DIR}/flights.json",
    "reservations": f"{DATA_DIR}/reservations.json",
    "flight_index": f"{DATA_DIR}/flight_index.json",
}


# ------------------------------------------------------------
# SERIALIZATION HELPERS
# ------------------------------------------------------------

def flight_to_dict(f):
    return {
        "flight_no": f.flight_no,
        "origin": f.origin,
        "destination": f.destination,
        "date": f.date,
        "cost": f.cost,
        "seats": f.seats,
        "booked": f.booked,
    }


def passenger_to_dict(p):
    return {
        "pid": p.pid,
        "name": p.name
    }


def reservation_to_dict(r):
    return {
        "res_id": r.res_id,
        "passenger_id": r.passenger_id,
        "flight_no": r.flight_no
    }


# ------------------------------------------------------------
# SAVE FUNCTION
# ------------------------------------------------------------

def save_data():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    # Passengers
    with open(FILES["passengers"], "w") as f:
        json.dump(
            {pid: passenger_to_dict(p) for pid, p in passengers.items()},
            f,
            indent=4
        )

    # Flights
    with open(FILES["flights"], "w") as f:
        json.dump(
            {fno: flight_to_dict(f) for fno, f in flights.items()},
            f,
            indent=4
        )

    # Reservations
    with open(FILES["reservations"], "w") as f:
        json.dump(
            {rid: reservation_to_dict(r) for rid, r in reservations.items()},
            f,
            indent=4
        )

    # Flight index
    with open(FILES["flight_index"], "w") as f:
        json.dump(flight_index, f, indent=4)

    print("✅ All data saved successfully!")


# ------------------------------------------------------------
# LOAD FUNCTION
# ------------------------------------------------------------

def load_data():
    if not os.path.exists(DATA_DIR):
        print("⚠️ No saved data found — starting fresh.")
        return

    # Passengers
    try:
        with open(FILES["passengers"], "r") as f:
            raw = json.load(f)
            for pid, pdata in raw.items():
                passengers[pid] = Passenger(pdata["pid"], pdata["name"])
    except:
        pass

    # Flights
    try:
        with open(FILES["flights"], "r") as f:
            raw = json.load(f)
            for fno, fdata in raw.items():
                fl = Flight(
                    fdata["flight_no"],
                    fdata["origin"],
                    fdata["destination"],
                    fdata["date"],
                    fdata["cost"],
                    fdata["seats"]
                )
                fl.booked = fdata["booked"]
                flights[fno] = fl
    except:
        pass

    # Reservations
    try:
        with open(FILES["reservations"], "r") as f:
            raw = json.load(f)
            for rid, rdata in raw.items():
                reservations[rid] = Reservation(
                    rdata["res_id"],
                    rdata["passenger_id"],
                    rdata["flight_no"]
                )
    except:
        pass

    # Flight index
    try:
        with open(FILES["flight_index"], "r") as f:
            idx = json.load(f)
            flight_index.update(idx)
    except:
        pass

    print("✅ Data loaded successfully!")
