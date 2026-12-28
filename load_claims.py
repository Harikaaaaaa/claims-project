import duckdb

con = duckdb.connect("claims.duckdb")

con.sql("CREATE OR REPLACE TABLE claims AS SELECT * FROM 'good_claims.csv'")

con.sql("SELECT COUNT(*) AS total FROM claims").show()
con.sql("SELECT * FROM claims LIMIT 3").show()

con.close()