import duckdb

con = duckdb.connect("github_issues.duckdb")
con.sql("SELECT number, title, labels FROM github.issues LIMIT 10").show()