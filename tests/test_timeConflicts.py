from datetime import time
import pytest
from app.logic.timeConflicts import is_overlap, get_overlap, parse_proposed_time


def test_exact_same_slot():
    # Same days, same times: conflict
    assert is_overlap("MWF", time(9, 20), time(10, 30),
                      "MWF", time(9, 20), time(10, 30)) == True


def test_partial_overlap():
    # 10:40-11:50 and 10:40-12:30 on the same days: conflict
    assert is_overlap("TR", time(10, 40), time(11, 50),
                      "TR", time(10, 40), time(12, 30)) == True


def test_one_inside_other():
    # 10:00-11:00 fits inside 9:00-12:00: conflict
    assert is_overlap("M", time(9, 0), time(12, 0),
                      "M", time(10, 0), time(11, 0)) == True


def test_touching_times():
    # One ends at 10:30, the other starts at 10:30: no conflict
    assert is_overlap("MWF", time(9, 20), time(10, 30),
                      "MWF", time(10, 30), time(11, 40)) == False


def test_same_time_different_days():
    # Same times, but MWF vs TR: no conflict
    assert is_overlap("MWF", time(9, 20), time(10, 30),
                      "TR", time(9, 20), time(10, 30)) == False


def test_share_one_day():
    # MW and WF share Wednesday and the times overlap: conflict
    assert is_overlap("MW", time(9, 0), time(10, 0),
                      "WF", time(9, 30), time(10, 30)) == True


def test_no_days():
    # A slot with no meeting days can't conflict
    assert is_overlap("", time(9, 0), time(10, 0),
                      "M", time(9, 0), time(10, 0)) == False


def test_morning_vs_evening():
    # 6:00-7:20 AM vs 6:00-7:20 PM (18:00-19:20): no conflict
    assert is_overlap("MWF", time(6, 0), time(7, 20),
                      "MWF", time(18, 0), time(19, 20)) == False


def test_afternoon_is_later_than_morning():
    # 1 PM (13:00) must count as later than 10 AM: no conflict
    assert is_overlap("TR", time(10, 0), time(11, 0),
                      "TR", time(13, 0), time(14, 0)) == False


def test_overlap_across_noon():
    # 11:30 AM-12:45 PM vs 12:30-1:45 PM: conflict
    assert is_overlap("TR", time(11, 30), time(12, 45),
                      "TR", time(12, 30), time(13, 45)) == True


def test_get_overlap_shared_part():
    # Proposed MWF 9:10-10:20 vs class MW 9:20-10:30: overlap is MW 9:20-10:20
    assert get_overlap("MWF", time(9, 10), time(10, 20),
                       "MW", time(9, 20), time(10, 30)) == (["M", "W"], time(9, 20), time(10, 20))


def test_get_overlap_class_starts_earlier_ends_later():
    # Class 8:00-12:00 covers the whole proposed 9:10-10:20: overlap is the proposed time
    assert get_overlap("F", time(9, 10), time(10, 20),
                       "MWF", time(8, 0), time(12, 0)) == (["F"], time(9, 10), time(10, 20))


def test_get_overlap_none():
    # Touching times: no overlap
    assert get_overlap("MWF", time(9, 10), time(10, 20),
                       "MWF", time(10, 20), time(11, 30)) == None


def test_parse_proposed_time_valid():
    # Days come back in weekday order, times as real time objects
    assert parse_proposed_time(["F", "M", "W"], "09:10", "10:20") == (["M", "W", "F"], time(9, 10), time(10, 20))


def test_parse_proposed_time_no_days():
    # No days picked: error
    with pytest.raises(ValueError):
        parse_proposed_time([], "09:10", "10:20")


def test_parse_proposed_time_missing_time():
    # Empty end time: error
    with pytest.raises(ValueError):
        parse_proposed_time(["M"], "09:10", "")


def test_parse_proposed_time_end_before_start():
    # End time before start time: error
    with pytest.raises(ValueError):
        parse_proposed_time(["M"], "10:20", "09:10")
