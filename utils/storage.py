import json
import os
import time

from data.passengers import passengers
from data.flights import flights, flight_index
from data.reservations import reservations

from models.passenger import Passenger
from models.flight import Flight
from models.reservation import Reservation
from utils.logger import log_persistence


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
# UTILS
# ------------------------------------------------------------

def _atomic_write(path, obj):
    """Write JSON to path atomically by writing to a temp file and renaming."""
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=4)
    os.replace(tmp, path)


def _load_json_if_exists(path):
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f) or {}
    except Exception:
        return {}


def _deep_merge(dest, src):
    """Recursively merge src into dest (both dicts). Mutates dest and also returns it."""
    for k, v in src.items():
        if k in dest and isinstance(dest[k], dict) and isinstance(v, dict):
            _deep_merge(dest[k], v)
        else:
            dest[k] = v
    return dest


# ------------------------------------------------------------
# SAVE FUNCTION (MERGING)
# ------------------------------------------------------------

def save_data():
    start_time = time.perf_counter()
    
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    # Passengers: merge existing on disk with in-memory passengers (in-memory overrides same pid)
    existing_passengers = _load_json_if_exists(FILES["passengers"]) or {}
    new_passengers = {pid: passenger_to_dict(p) for pid, p in passengers.items()}
    existing_passengers.update(new_passengers)
    _atomic_write(FILES["passengers"], existing_passengers)

    # Flights: merge existing with in-memory flights (in-memory overrides same fno)
    existing_flights = _load_json_if_exists(FILES["flights"]) or {}
    new_flights = {fno: flight_to_dict(f) for fno, f in flights.items()}
    existing_flights.update(new_flights)
    _atomic_write(FILES["flights"], existing_flights)

    # Reservations: merge
    existing_res = _load_json_if_exists(FILES["reservations"]) or {}
    new_res = {rid: reservation_to_dict(r) for rid, r in reservations.items()}
    existing_res.update(new_res)
    _atomic_write(FILES["reservations"], existing_res)

    # Flight index: deep merge so nested origins/destinations are preserved
    existing_index = _load_json_if_exists(FILES["flight_index"]) or {}
    new_index = flight_index or {}
    _deep_merge(existing_index, new_index)
    _atomic_write(FILES["flight_index"], existing_index)

    total_records = len(passengers) + len(flights) + len(reservations)
    duration_ms = (time.perf_counter() - start_time) * 1000
    log_persistence("SAVE_DATA", total_records, duration_ms)
    
    print("✅ All data saved successfully!")


# ------------------------------------------------------------
# LOAD FUNCTION
# ------------------------------------------------------------

def load_data():
    start_time = time.perf_counter()
    
    if not os.path.exists(DATA_DIR):
        print("⚠️ No saved data found — starting fresh.")
        return

    # Clear in-memory containers first to avoid silent merges/duplicates
    passengers.clear()
    flights.clear()
    reservations.clear()
    flight_index.clear()

    # Passengers
    try:
        with open(FILES["passengers"], "r", encoding="utf-8") as f:
            raw = json.load(f)
            for pid, pdata in raw.items():
                passengers[pid] = Passenger(pdata["pid"], pdata["name"])
    except Exception:
        # ignore malformed or missing passenger data
        pass

    # Flights
    try:
        with open(FILES["flights"], "r", encoding="utf-8") as f:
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
                fl.booked = fdata.get("booked", 0)
                flights[fno] = fl
    except Exception:
        pass

    # Reservations
    try:
        with open(FILES["reservations"], "r", encoding="utf-8") as f:
            raw = json.load(f)
            for rid, rdata in raw.items():
                res = Reservation(
                    rdata["res_id"],
                    rdata["passenger_id"],
                    rdata["flight_no"]
                )
                reservations[rid] = res
    except Exception:
        pass

    # Flight index
    try:
        with open(FILES["flight_index"], "r", encoding="utf-8") as f:
            idx = json.load(f)
            flight_index.update(idx)
    except Exception:
        pass
    
    total_records = len(passengers) + len(flights) + len(reservations)
    duration_ms = (time.perf_counter() - start_time) * 1000
    log_persistence("LOAD_DATA", total_records, duration_ms)
    
    print("✅ Data loaded successfully!")
