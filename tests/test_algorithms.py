from models.flight import Flight

import algorithms.indexing as indexing
import algorithms.searching as searching
import algorithms.sorting as sorting
import data.flights as df


def make_flight(fno, o, d, date, cost, seats=3):
    f = Flight(fno, o, d, date, cost, seats)
    df.flights[fno] = f
    return f


def test_add_to_index_and_search():
    f1 = make_flight("F10", "LON", "PAR", "2025-12-24", 50)
    f2 = make_flight("F11", "LON", "PAR", "2025-12-24", 70)

    indexing.add_to_index(f1)
    indexing.add_to_index(f2)

    results = searching.search_flights("LON", "PAR", "2025-12-24")
    # should return Flight objects for F10 and F11 (order preserved as added)
    assert any(f.flight_no == "F10" for f in results)
    assert any(f.flight_no == "F11" for f in results)


def test_search_returns_empty_when_missing():
    results = searching.search_flights("NO", "WHERE", "2099-01-01")
    assert results == []


def test_sort_by_cost_and_date():
    # create flights with varying cost and dates
    f1 = Flight("S1", "A", "B", "2025-01-01", 300, 5)
    f2 = Flight("S2", "A", "B", "2025-01-02", 100, 5)
    f3 = Flight("S3", "A", "B", "2024-12-31", 200, 5)

    sorted_by_cost = sorting.sort_flights_by_cost([f1, f2, f3], descending=True)
    assert [f.flight_no for f in sorted_by_cost] == ["S1", "S3", "S2"]

    sorted_by_date = sorting.sort_flights_by_date([f1, f2, f3])
    assert [f.flight_no for f in sorted_by_date] == ["S3", "S1", "S2"]

