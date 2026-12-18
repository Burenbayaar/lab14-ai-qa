"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import check_uniqueness


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

# TODO: U2 болон бусад 5 хэмжүүрийн тестүүд

from check_staff import (
    check_completeness,
    check_validity,
    check_consistency,
    check_accuracy,
    check_timeliness,
    k_anonymity,
)

def test_u2_duplicate_id():
    rows = rows_of(row(), row(firstname="Сүх"))
    assert 3 in [n for n, _ in check_uniqueness(rows)]

def test_completeness_bad():
    assert check_completeness(rows_of(row(email="")))

def test_completeness_clean():
    assert check_completeness(rows_of(row())) == []

def test_validity_bad():
    assert check_validity(rows_of(row(email="invalid")))

def test_validity_clean():
    assert check_validity(rows_of(row())) == []

def test_consistency_bad():
    assert check_consistency(rows_of(row(education="магистр")))

def test_consistency_clean():
    assert check_consistency(rows_of(row())) == []

def test_accuracy_bad():
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    assert check_accuracy(rows_of(row(unit_id="U99")), units)

def test_accuracy_clean():
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    assert check_accuracy(rows_of(row()), units) == []

def test_timeliness_bad():
    assert check_timeliness(rows_of(row(updated_at="2024-08-31")))

def test_timeliness_boundary():
    assert check_timeliness(
        rows_of(row(updated_at="2024-09-01"))
    ) == []

def test_timeliness_clean():
    assert check_timeliness(rows_of(row())) == []

def test_k_anonymity_unique():
    assert k_anonymity(rows_of(row())) == [2]

def test_k_anonymity_group():
    rows = rows_of(row(), row(staff_id="S10002"))
    assert k_anonymity(rows) == []
