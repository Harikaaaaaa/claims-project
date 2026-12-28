import duckdb

con = duckdb.connect("claims.duckdb")

print("1. The 3 biggest denied claims")
con.sql("""
    SELECT claim_id, insurer, amount
    FROM claims
    WHERE status = 'denied'
    ORDER BY amount DESC
    LIMIT 3
""").show()

print("2. Denied claims and money stuck for each insurer")
con.sql("""
    SELECT insurer, COUNT(*) AS denied_claims, SUM(amount) AS money_stuck
    FROM claims
    WHERE status = 'denied'
    GROUP BY insurer
    ORDER BY money_stuck DESC
""").show()
print("3. Paid claims and money paid for each insurer")
con.sql("""
    SELECT insurer, COUNT(*) AS paid_claims, SUM(amount) AS money_paid
    FROM claims
    WHERE status = 'paid'
    GROUP BY insurer
    ORDER BY money_paid DESC
""").show()
print("4. Claims for each status")
con.sql("""
    SELECT status, COUNT(*) AS total
    FROM claims
    GROUP BY status
""").show()
print("5. Denial rate for each insurer")
con.sql("""
    SELECT insurer,
           COUNT(*) AS total,
           SUM(CASE WHEN status = 'denied' THEN 1 ELSE 0 END) AS denied,
           ROUND(100.0 * SUM(CASE WHEN status = 'denied' THEN 1 ELSE 0 END) / COUNT(*), 1) AS denial_rate
    FROM claims
    GROUP BY insurer
    ORDER BY denial_rate DESC
""").show()
con.close()