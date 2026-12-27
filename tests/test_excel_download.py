"""Offline regression tests for the secondary Excel export endpoint (issue #488)."""

import os
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))
# The Flask app loads its YAML configuration relative to the repository root.
os.chdir(REPO_ROOT)

from app import app as flask_app
from app.controllers.admin_routes import excelDownload
from app.logic import authorizedUser


class _FakeUser:
    is_authenticated = True
    isAdmin = True


class _FakeAuthorizedUser:
    def __init__(self):
        self.user = _FakeUser()


@pytest.fixture
def client(monkeypatch):
    # Bypass the database-backed admin lookup; this test only exercises the export view.
    monkeypatch.setattr(authorizedUser, "AuthorizedUser", _FakeAuthorizedUser)
    flask_app.config.update(TESTING=True, PROPAGATE_EXCEPTIONS=False)
    return flask_app.test_client()


def install_excel_fakes(monkeypatch, tmp_path):
    calls = {"term_get": [], "crossListed": [], "specialTopics": []}
    fake_term = object()

    class FakeTerm:
        termCode = "termCode"

        @classmethod
        def get(cls, *args, **kwargs):
            calls["term_get"].append((args, kwargs))
            return fake_term

    class FakeExcelMaker:
        def make_cross_listed_file(self, term):
            calls["crossListed"].append(term)
            path = tmp_path / "cross_listed_courses.xlsx"
            path.write_bytes(b"cross-listed workbook")
            return str(path)

        def make_special_topics_file(self, term):
            calls["specialTopics"].append(term)
            path = tmp_path / "special_topics_courses.xlsx"
            path.write_bytes(b"special-topics workbook")
            return str(path)

    monkeypatch.setattr(excelDownload, "Term", FakeTerm)
    monkeypatch.setattr(excelDownload, "ExcelMaker", FakeExcelMaker)
    return calls, fake_term


@pytest.mark.parametrize(
    "excel_type, maker_call, filename, payload",
    [
        ("crossListed", "crossListed", "cross_listed_courses.xlsx", b"cross-listed workbook"),
        ("specialTopics", "specialTopics", "special_topics_courses.xlsx", b"special-topics workbook"),
    ],
)
def test_supported_export_types_download_the_expected_workbook(client, monkeypatch, tmp_path, excel_type, maker_call, filename, payload):
    calls, fake_term = install_excel_fakes(monkeypatch, tmp_path)

    response = client.get("/excel/{0}/202112".format(excel_type))

    assert response.status_code == 200
    assert response.data == payload
    assert calls[maker_call] == [fake_term]
    other_call = "specialTopics" if maker_call == "crossListed" else "crossListed"
    assert calls[other_call] == []
    assert len(calls["term_get"]) == 1
    disposition = response.headers.get("Content-Disposition", "")
    assert "attachment" in disposition.lower()
    assert filename in disposition


@pytest.mark.parametrize("excel_type", ["conflicts", "crosslisted", "specialtopics", "CROSSLISTED", "unknown"])
def test_unsupported_export_types_return_404_without_generating_a_file(client, monkeypatch, tmp_path, excel_type):
    calls, _ = install_excel_fakes(monkeypatch, tmp_path)

    response = client.get("/excel/{0}/202112".format(excel_type))

    assert response.status_code == 404
    # The type is rejected before any term lookup or workbook generation happens.
    assert calls == {"term_get": [], "crossListed": [], "specialTopics": []}
