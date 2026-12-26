import csv

file = open("claims.csv")
claims = list(csv.DictReader(file))

denied = 0
money_stuck = 0
paid = 0

for claim in claims:
    if claim["status"] == "denied":
        denied = denied + 1
        money_stuck = money_stuck + int(claim["amount"])
    if claim["status"] == "paid":
        paid = paid + 1

print("Total claims:", len(claims))
print("Denied claims:", denied)
print("Money stuck:", money_stuck)
print("Paid claims:", paid)