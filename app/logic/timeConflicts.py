from datetime import datetime

from app.models.models import Course, BannerSchedule, CrossListed

WEEKDAYS = "MTWRF"


def is_overlap(days_a, start_a, end_a, days_b, start_b, end_b):
    """
    True if a person couldn't attend both time slots: they share a day
    and their times overlap. Touching times (10:30 end / 10:30 start) don't count.
    """
    if not set(days_a) & set(days_b):
        return False
    return start_a < end_b and start_b < end_a


def get_overlap(days_a, start_a, end_a, days_b, start_b, end_b):
    """
    The part two time slots have in common: (shared days, start, end).
    None if they don't overlap.
    """
    if not is_overlap(days_a, start_a, end_a, days_b, start_b, end_b):
        return None
    shared_days = [d for d in WEEKDAYS if d in days_a and d in days_b]
    return shared_days, max(start_a, start_b), min(end_a, end_b)


def parse_proposed_time(days, start, end):
    """
    Checks the "Check for schedule conflicts" form. Returns (days, start, end)
    with real time objects, or raises ValueError with a message for the user.
    """
    days = [d for d in WEEKDAYS if d in days]
    if not days:
        raise ValueError("Pick at least one day.")
    try:
        start = datetime.strptime(start, "%H:%M").time()
        end = datetime.strptime(end, "%H:%M").time()
    except (TypeError, ValueError):
        raise ValueError("Enter both a start time and an end time.")
    if start >= end:
        raise ValueError("The end time must be after the start time.")
    return days, start, end


def get_term_courses(term_id):
    """On-campus courses in the term that have a real meeting time. Cross-listed courses appear once."""
    courses = (Course.select(Course, BannerSchedule)
                     .join(BannerSchedule)
                     .where(Course.term == term_id,
                            Course.offCampusFlag == False,
                            BannerSchedule.sid != "ZZZ",
                            BannerSchedule.startTime.is_null(False),
                            BannerSchedule.endTime.is_null(False)))

    # Show each cross-listed course once: skip the copies
    copies = {row.crosslistedCourse_id for row in
              CrossListed.select().where(CrossListed.term == term_id,
                                         CrossListed.crosslistedCourse != CrossListed.courseId)}
    return [c for c in courses if c.cId not in copies]


def get_courses_overlapping(term_id, days, start, end):
    """
    Every course in the term that meets on one of the given days at an overlapping time.
    Each result has the course plus the overlapping days and times, earliest first.
    """
    results = []
    for course in get_term_courses(term_id):
        slot = course.schedule
        overlap = get_overlap(days, start, end,
                              {d.day for d in slot.days}, slot.startTime, slot.endTime)
        if overlap:
            shared_days, overlap_start, overlap_end = overlap
            results.append({"course": course,
                            "days": shared_days,
                            "start": overlap_start,
                            "end": overlap_end})
    results.sort(key=lambda r: (r["start"], r["end"]))
    return results


def get_time_conflict_groups(term_id):
    """
    Returns one group per time slot in the term. Each group has the slot and every
    course in that slot or in a slot that overlaps it. Only groups with 2+ courses.
    """
    courses = get_term_courses(term_id)

    # Group courses by their time slot
    courses_by_slot = {}
    for course in courses:
        courses_by_slot.setdefault(course.schedule.sid, []).append(course)

    slots = {sid: group[0].schedule for sid, group in courses_by_slot.items()}
    slot_days = {sid: {d.day for d in slot.days} for sid, slot in slots.items()}

    groups = []
    for sid, slot in slots.items():
        members = []
        for other_sid, other in slots.items():
            if is_overlap(slot_days[sid], slot.startTime, slot.endTime,
                          slot_days[other_sid], other.startTime, other.endTime):
                members.extend(courses_by_slot[other_sid])
        if len(members) >= 2:
            groups.append({"slot": slot, "courses": members})

    groups.sort(key=lambda g: g["slot"].order)
    return groups
