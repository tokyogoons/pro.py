import csv
from collections import Counter

language_counter = Counter()

with open("data.csv", encoding="utf-8") as csv_file:
    csv_reader = csv.DictReader(csv_file)
    for row in csv_reader:
        language_counter.update(row["LanguagesWorkedWith"].split(";"))

print(language_counter)
