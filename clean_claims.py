import csv

file = open("all_claims.csv")
claims = list(csv.DictReader(file))

good = []
bad = []
seen_ids = []

for claim in claims:
    if claim["amount"] == "":
        claim["reason"] = "missing amount"
        bad.append(claim)
    elif int(claim["amount"]) < 0:
        claim["reason"] = "negative amount"
        bad.append(claim)
    elif claim["claim_id"] in seen_ids:
        claim["reason"] = "repeated claim"
        bad.append(claim)
    else:
        good.append(claim)
        seen_ids.append(claim["claim_id"])

print("Total rows:", len(claims))
print("Good rows:", len(good))
print("Bad rows:", len(bad))

good_file = open("good_claims.csv", "w", newline="")
writer = csv.DictWriter(good_file, fieldnames=["claim_id", "insurer", "amount", "status"])
writer.writeheader()
writer.writerows(good)
good_file.close()

bad_file = open("bad_claims.csv", "w", newline="")
writer = csv.DictWriter(bad_file, fieldnames=["claim_id", "insurer", "amount", "status", "reason"])
writer.writeheader()
writer.writerows(bad)
bad_file.close()

print("Saved good_claims.csv and bad_claims.csv")