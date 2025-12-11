import json
import os

from models.flight import Flight
from models.passenger import Passenger
from models.reservation import Reservation

import utils.storage as storage
import data.flights as df
import data.passengers as dp
import data.reservations as dr


def test_save_writes_files(tmp_data_store):
    # populate in-memory data
    p = Passenger("p1", "Alice")
    dp.passengers[p.pid] = p

    f = Flight("F1", "A", "B", "2025-12-01", 100, 3)
    df.flights[f.flight_no] = f
    df.flight_index.setdefault("A", {}).setdefault("B", {}).setdefault("2025-12-01", []).append(f.flight_no)

    r = Reservation("r1", p.pid, f.flight_no)
    dr.reservations[r.res_id] = r

    # call save
    storage.save_data()

    # assert files exist
    for key in ("passengers", "flights", "reservations", "flight_index"):
        path = storage.FILES[key]
        assert os.path.exists(path)

    # load raw JSON to inspect
    with open(storage.FILES["passengers"], "r") as fh:
        raw_p = json.load(fh)
    assert "p1" in raw_p
    assert raw_p["p1"]["name"] == "Alice"

    with open(storage.FILES["flights"], "r") as fh:
        raw_f = json.load(fh)
    assert "F1" in raw_f
    assert raw_f["F1"]["origin"] == "A"

    with open(storage.FILES["reservations"], "r") as fh:
        raw_r = json.load(fh)
    assert "r1" in raw_r

    with open(storage.FILES["flight_index"], "r") as fh:
        raw_idx = json.load(fh)
    assert "A" in raw_idx


def test_load_restores_state(tmp_data_store):
    # create JSON files manually
    tmp_dir = str(tmp_data_store)

    passengers = {"p2": {"pid": "p2", "name": "Bob"}}
    flights = {"F2": {"flight_no": "F2", "origin": "X", "destination": "Y", "date": "2025-11-30", "cost": 200, "seats": 2, "booked": 1}}
    reservations = {"r2": {"res_id": "r2", "passenger_id": "p2", "flight_no": "F2"}}
    flight_index = {"X": {"Y": {"2025-11-30": ["F2"]}}}

    with open(storage.FILES["passengers"], "w") as fh:
        json.dump(passengers, fh)
    with open(storage.FILES["flights"], "w") as fh:
        json.dump(flights, fh)
    with open(storage.FILES["reservations"], "w") as fh:
        json.dump(reservations, fh)
    with open(storage.FILES["flight_index"], "w") as fh:
        json.dump(flight_index, fh)

    # call load
    storage.load_data()

    # assert in-memory state populated
    assert "p2" in dp.passengers
    assert dp.passengers["p2"].name == "Bob"
    assert "F2" in df.flights
    assert df.flights["F2"].booked == 1
    assert "r2" in dr.reservations
    assert df.flight_index["X"]["Y"]["2025-11-30"] == ["F2"]


def test_load_handles_missing_and_corrupt(tmp_data_store, monkeypatch):
    # ensure missing files do not raise
    # no files created
    storage.load_data()  # should not raise

    # create a corrupt JSON file for flights
    with open(storage.FILES["flights"], "w") as fh:
        fh.write("{this is not: valid json}")

    # create valid passengers file
    with open(storage.FILES["passengers"], "w") as fh:
        json.dump({"p3": {"pid": "p3", "name": "Eve"}}, fh)

    # calling load should not raise despite corrupt flights file
    storage.load_data()
    assert "p3" in dp.passengers

