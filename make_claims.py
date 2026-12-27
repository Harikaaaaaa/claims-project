import csv
import random

random.seed(42)

insurers = ["Bayline", "Harbor", "Evergreen"]

file = open("all_claims.csv", "w", newline="")
writer = csv.writer(file)
writer.writerow(["claim_id", "insurer", "amount", "status"])

for number in range(1, 5001):
    insurer = random.choice(insurers)
    amount = random.randint(100, 5000)
    status = random.choice(["paid", "paid", "paid", "denied"])
    writer.writerow([number, insurer, amount, status])

file.close()
print("Created 5000 claims")