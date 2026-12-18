import csv
import re
import sys

FIELDS = ["name", "email", "age", "country", "role"]

def check_data(filename):
    with open(filename, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    errors = []
    emails = {}

    print(f"Файл: {filename}")
    print(f"Нийт өгөгдлийн мөр: {len(rows)}")

    if len(rows) != 20:
        errors.append(f"Мөрийн тоо: {len(rows)}, 20 байх ёстой")

    for number, row in enumerate(rows, start=2):

        for field in FIELDS:
            if not (row.get(field) or "").strip():
                errors.append(f"Мөр {number}: {field} хоосон")

        email = (row.get("email") or "").strip()

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            errors.append(f"Мөр {number}: email формат буруу")

        if email:
            if email in emails:
                errors.append(
                    f"Мөр {emails[email]}, {number}: {email} давхардсан"
                )
            else:
                emails[email] = number

        try:
            age = int(row.get("age") or "")
            if not 0 < age < 120:
                errors.append(f"Мөр {number}: age={age} мужаас гадуур")
        except ValueError:
            errors.append(f"Мөр {number}: age бүхэл тоо биш")

    for error in errors:
        print(error)

    print(f"Нийт асуудал: {len(errors)}")

    if not errors:
        print("PASS: Өгөгдлийн чанарын шалгалт амжилттай")
    else:
        print("FAIL: Өгөгдлийн чанарын асуудал илэрсэн")

    return len(errors)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Хэрэглээ: python3 check_data.py users.csv")

    sys.exit(1 if check_data(sys.argv[1]) else 0)
