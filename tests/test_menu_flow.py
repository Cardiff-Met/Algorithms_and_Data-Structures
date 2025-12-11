import builtins

import utils.menu as menu
import data.passengers as dp
import data.flights as df
import data.reservations as dr


def _set_input(monkeypatch, seq):
    it = iter(seq)

    def fake_input(prompt=""):
        try:
            return next(it)
        except StopIteration:
            return ""

    monkeypatch.setattr(builtins, "input", fake_input)


def test_full_menu_flow(monkeypatch, capsys, fixed_ids):
    """Step-by-step test of menu functionality with explicit checks after each operation."""
    # ensure menu uses the deterministic ID generator
    monkeypatch.setattr(menu, "generate_id", fixed_ids)

    # 1) Add Passenger
    _set_input(monkeypatch, ["Test Passenger"])  # name
    menu.add_passenger()
    # the first generated id should be 'id1'
    assert "id1" in dp.passengers
    assert dp.passengers["id1"].name == "Test Passenger"

    # 2) Add Flight
    _set_input(monkeypatch, ["FL100", "AAA", "BBB", "2025-12-01", "123.45", "2"])  # flight fields
    menu.add_flight()
    assert "FL100" in df.flights
    f = df.flights["FL100"]
    assert f.origin == "AAA"
    assert f.destination == "BBB"
    assert f.date == "2025-12-01"
    assert f.cost == 123.45
    assert f.seats == 2
    assert f.booked == 0

    # 3) Search Flights (should find the flight)
    _set_input(monkeypatch, ["AAA", "BBB", "2025-12-01"])  # search params
    menu.search_flights_menu()
    out = capsys.readouterr().out
    assert "Flights found:" in out
    assert "FL100" in out or "Flight(FL100" in out

    # 4) Book Reservation
    _set_input(monkeypatch, ["id1", "FL100"])  # passenger id, flight no
    menu.book_reservation()
    out = capsys.readouterr().out
    assert "Reservation successful!" in out
    # reservation id should be 'id2'
    assert "id2" in dr.reservations
    assert df.flights["FL100"].booked == 1

    # 6) View All Flights (prints the flight with booked=1)
    menu.view_all_flights()
    out = capsys.readouterr().out
    assert "All flights:" in out
    assert "FL100" in out

    # 5) Cancel Reservation
    _set_input(monkeypatch, ["id2"])  # reservation id
    menu.cancel_reservation()
    out = capsys.readouterr().out
    assert "Reservation cancelled." in out
    assert "id2" not in dr.reservations
    assert df.flights["FL100"].booked == 0

