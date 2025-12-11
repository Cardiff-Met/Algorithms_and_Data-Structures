import json
import itertools

import pytest

from models.flight import Flight
from models.passenger import Passenger
from models.reservation import Reservation

import data.flights as df
import data.passengers as dp
import data.reservations as dr
import utils.storage as storage
import utils.id_generator as id_gen


@pytest.fixture(autouse=True)
def clear_data():
    """Clear in-memory data before each test."""
    df.flights.clear()
    df.flight_index.clear()
    dp.passengers.clear()
    dr.reservations.clear()
    yield
    df.flights.clear()
    df.flight_index.clear()
    dp.passengers.clear()
    dr.reservations.clear()


@pytest.fixture
def tmp_data_store(tmp_path, monkeypatch):
    """Point storage.DATA_DIR and FILES to a temporary directory."""
    tmp_dir = tmp_path / "data_store"
    # ensure the directory exists so tests can write files into it
    tmp_dir.mkdir(parents=True, exist_ok=True)
    # monkeypatch the DATA_DIR and FILES mapping
    monkeypatch.setattr(storage, "DATA_DIR", str(tmp_dir))
    monkeypatch.setattr(storage, "FILES", {
        "passengers": f"{str(tmp_dir)}/passengers.json",
        "flights": f"{str(tmp_dir)}/flights.json",
        "reservations": f"{str(tmp_dir)}/reservations.json",
        "flight_index": f"{str(tmp_dir)}/flight_index.json",
    })
    return tmp_dir


@pytest.fixture
def fixed_ids(monkeypatch):
    """Patch id generator to return deterministic ids: id1, id2, ..."""
    gen = (f"id{i}" for i in itertools.count(1))

    def fake_generate(prefix=""):
        return f"{prefix}{next(gen)}"

    monkeypatch.setattr(id_gen, "generate_id", fake_generate)
    return fake_generate
