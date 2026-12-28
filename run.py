"""Offline review routing. No identity system changes."""
import csv
from pathlib import Path


def route(row):
    grade = row["grade"]
    count = int(row["origins"])
    keys = ("matched", "privileged", "confirmed_misuse")
    if grade not in {"A", "B", "C"} or count < 1 or any(
        row[k] not in {"yes", "no"} for k in keys
    ):
        raise ValueError("Check source grade, origin count and yes/no fields")
    if row["confirmed_misuse"] == "yes":
        return "Incident response"
    if grade == "C" or (grade == "B" and count < 2):
        return "Verify source"
    if row["matched"] == "no":
        return "Match identity"
    return "Privileged recovery" if row["privileged"] == "yes" else "Recovery"


def cases():
    with Path(__file__).with_name("cases.csv").open(newline="") as stream:
        return list(csv.DictReader(stream))


if __name__ == "__main__":
    for case in cases():
        print(case["case"], route(case))
