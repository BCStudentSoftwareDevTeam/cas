from datetime import time
from app.logic.timeConflicts import is_overlap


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
