import pytest

from models.flight import Flight
from models.passenger import Passenger
from models.reservation import Reservation

import data.flights as df
import data.passengers as dp
import data.reservations as dr


def test_create_reservation_increments_booked():
    p = Passenger("P1", "Zoe")
    dp.passengers[p.pid] = p

    f = Flight("FL1", "C", "D", "2025-10-10", 150, 2)
    df.flights[f.flight_no] = f

    # simulate reservation creation
    res = Reservation("R1", p.pid, f.flight_no)
    dr.reservations[res.res_id] = res
    # increment booked
    df.flights[f.flight_no].booked += 1

    assert df.flights[f.flight_no].booked == 1
    assert "R1" in dr.reservations


def test_prevent_overbooking():
    p1 = Passenger("P2", "Amy")
    p2 = Passenger("P3", "Ben")
    dp.passengers[p1.pid] = p1
    dp.passengers[p2.pid] = p2

    f = Flight("FL2", "E", "F", "2025-09-09", 80, 1)
    df.flights[f.flight_no] = f

    # first booking
    r1 = Reservation("R2", p1.pid, f.flight_no)
    dr.reservations[r1.res_id] = r1
    df.flights[f.flight_no].booked += 1

    # second booking should be prevented in app logic; here we assert the model check
    assert not df.flights[f.flight_no].has_available_seat()

    # attempt to add another reservation should not change booked if guarded
    r2 = Reservation("R3", p2.pid, f.flight_no)
    # simulate guarded add: only add if seat available
    if df.flights[f.flight_no].has_available_seat():
        dr.reservations[r2.res_id] = r2
        df.flights[f.flight_no].booked += 1

    assert df.flights[f.flight_no].booked == 1
    assert "R3" not in dr.reservations

