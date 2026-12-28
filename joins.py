import duckdb

con = duckdb.connect("claims.duckdb")

con.sql("CREATE OR REPLACE TABLE insurers AS SELECT * FROM 'insurers.csv'")

con.sql("""
    SELECT claims.claim_id, claims.insurer, claims.amount, insurers.plan_type
    FROM claims
    JOIN insurers ON claims.insurer = insurers.insurer
    ORDER BY claims.claim_id
    LIMIT 3
""").show()

con.close()