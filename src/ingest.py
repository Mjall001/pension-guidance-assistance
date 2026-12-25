import csv

with open('data/sources.csv', 'r', newline="", encoding="utf-8") as csv_file:
    csv_reader = csv.reader(csv_file)

    for row in csv.DictReader(csv_file):
        print(row["URL"], row["Title"])
