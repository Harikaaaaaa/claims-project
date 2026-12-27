import csv

file = open("all_claims.csv")
claims = list(csv.DictReader(file))

total_by_insurer = {}
denied_by_insurer = {}

for claim in claims:
    insurer = claim["insurer"]
    if insurer not in total_by_insurer:
        total_by_insurer[insurer] = 0
        denied_by_insurer[insurer] = 0
    total_by_insurer[insurer] = total_by_insurer[insurer] + 1
    if claim["status"] == "denied":
        denied_by_insurer[insurer] = denied_by_insurer[insurer] + 1

for insurer in total_by_insurer:
    rate = denied_by_insurer[insurer] / total_by_insurer[insurer] * 100
    print(insurer, "denial rate:", round(rate), "%")