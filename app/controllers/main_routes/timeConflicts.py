from app.controllers.main_routes import *
from app.controllers.main_routes.main_routes import *

from app.allImports import *
from app.loadConfig import load_config
from app.logic.timeConflicts import get_time_conflict_groups, get_courses_overlapping, parse_proposed_time


@main_bp.route("/timeConflicts/", defaults={"tid": 0}, methods=["GET"])
@main_bp.route("/timeConflicts/<tid>", methods=["GET"])
def time_conflicts(tid):
    """Read-only page listing every time conflict on campus for a term, grouped by time slot."""
    terms = Term.select().order_by(Term.termCode.desc())
    if int(tid) == 0:
        tid = terms[0].termCode  # default to the newest term

    currentTerm = Term.get_or_none(Term.termCode == tid)
    if currentTerm is None:
        abort(404)

    groups = get_time_conflict_groups(currentTerm.termCode)

    # "Check for schedule conflicts" form: only runs once the form has been submitted
    proposed = {"days": request.args.getlist("days"),
                "start": request.args.get("start", ""),
                "end": request.args.get("end", "")}
    checkResults = None
    checkError = None
    if "check" in request.args:
        try:
            days, start, end = parse_proposed_time(proposed["days"], proposed["start"], proposed["end"])
            checkResults = get_courses_overlapping(currentTerm.termCode, days, start, end)
        except ValueError as e:
            checkError = str(e)


    # Coming from a Schedule link on the Courses page: only show that slot's group
    selectedSlot = request.args.get("slot")
    if selectedSlot:
        groups = [g for g in groups if g["slot"].sid == selectedSlot]

    return render_template("timeConflicts.html",
                           selectedSlot=selectedSlot,
                           groups=groups,
                           proposed=proposed,
                           checkResults=checkResults,
                           checkError=checkError,
                           allTerms=terms,
                           currentTerm=currentTerm,
                           cfg=load_config())
