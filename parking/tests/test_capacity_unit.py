"""Pruebas unitarias de peak_occupancy: función pura, sin base de datos ni Django."""

from datetime import datetime, timedelta

import pytest

from parking.capacity import peak_occupancy

BASE = datetime(2026, 12, 7, 7, 0)


def at(hour, minute=0):
    return BASE.replace(hour=hour, minute=minute)


def interval(start_hour, end_hour):
    return at(start_hour), at(end_hour)


WINDOW = interval(8, 12)


def test_without_intervals_occupancy_is_zero():
    assert peak_occupancy([], *WINDOW) == 0


def test_single_interval_inside_window_counts_once():
    assert peak_occupancy([interval(9, 10)], *WINDOW) == 1


def test_identical_intervals_are_counted_individually():
    assert peak_occupancy([interval(9, 11)] * 3, *WINDOW) == 3


def test_partial_overlap_counts_both_vehicles():
    assert peak_occupancy([interval(8, 10), interval(9, 11)], *WINDOW) == 2


def test_nested_interval_counts_both_vehicles():
    assert peak_occupancy([interval(8, 12), interval(9, 10)], *WINDOW) == 2


def test_disjoint_intervals_reuse_the_same_space():
    assert peak_occupancy([interval(8, 9), interval(10, 11)], *WINDOW) == 1


def test_adjacent_intervals_release_before_next_entry():
    """Una salida a las 10:00 libera el cupo para la entrada de las 10:00."""
    assert peak_occupancy([interval(8, 10), interval(10, 12)], *WINDOW) == 1


@pytest.mark.parametrize(
    "outside",
    [interval(6, 8), interval(12, 14), interval(5, 7)],
    ids=["termina-al-inicio", "empieza-al-final", "antes-de-la-ventana"],
)
def test_intervals_outside_or_touching_the_window_are_ignored(outside):
    assert peak_occupancy([outside], *WINDOW) == 0


def test_interval_wider_than_window_is_clipped_and_counted():
    assert peak_occupancy([interval(6, 14)], *WINDOW) == 1


def test_overlap_outside_window_does_not_raise_peak():
    """Dos vehículos coinciden de 13:00 a 14:00, fuera de la ventana consultada."""
    intervals = [interval(11, 14), interval(13, 15)]
    assert peak_occupancy(intervals, *WINDOW) == 1


def test_peak_is_maximum_not_total_of_intervals():
    intervals = [interval(8, 9), interval(8, 9), interval(10, 11), interval(11, 12)]
    assert peak_occupancy(intervals, *WINDOW) == 2


def test_order_of_intervals_does_not_change_result():
    intervals = [interval(10, 12), interval(8, 10), interval(9, 11)]
    assert peak_occupancy(intervals, *WINDOW) == peak_occupancy(sorted(intervals), *WINDOW)
    assert peak_occupancy(intervals, *WINDOW) == 2


def test_minute_precision_is_respected():
    first = (at(9), at(9, 30))
    second = (at(9, 29), at(10))
    third = (at(9, 30), at(10))
    assert peak_occupancy([first, second], *WINDOW) == 2
    assert peak_occupancy([first, third], *WINDOW) == 1


def test_larger_load_matches_expected_peak():
    """Cien reservas escalonadas de 30 minutos que inician cada 15 minutos."""
    start = at(8)
    intervals = [
        (start + timedelta(minutes=15 * i), start + timedelta(minutes=15 * i + 30))
        for i in range(100)
    ]
    window = (start, start + timedelta(hours=30))
    assert peak_occupancy(intervals, *window) == 2
