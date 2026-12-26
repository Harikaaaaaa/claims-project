import csv

file = open("claims.csv")
claims = list(csv.DictReader(file))

denied_by_insurer = {}

for claim in claims:
    insurer = claim["insurer"]
    if insurer not in denied_by_insurer:
        denied_by_insurer[insurer] = 0
    if claim["status"] == "denied":
        denied_by_insurer[insurer] = denied_by_insurer[insurer] + 1

print(denied_by_insurer)