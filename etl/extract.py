import csv

def extract_data(path="data/input.csv"):
    rows = []
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)

    # This step is done to test feature extract step named branch
    # This step is second change done to test feature extract step named branch
    return rows