"""Runs queries.sql and prints the results."""
import sqlite3
import pandas as pd

conn = sqlite3.connect("shop.db")
sql = open("queries.sql", encoding="utf-8").read()
for i, query in enumerate([q for q in sql.split(";") if "SELECT" in q], start=1):
    print(f"\n=== Query {i} ===")
    print(pd.read_sql_query(query, conn).to_string(index=False))
