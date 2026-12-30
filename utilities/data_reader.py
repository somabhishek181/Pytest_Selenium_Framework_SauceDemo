import csv
from pathlib import Path


def read_csv_data(file_name):
    file_path = (Path(__file__).resolve().parent.parent / "test_data" / file_name)

    test_data = []

    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            test_data.append(row)
    return test_data