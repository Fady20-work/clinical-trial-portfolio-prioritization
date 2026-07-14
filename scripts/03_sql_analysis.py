import sqlite3
import pandas as pd

# Load data and write to SQLite
df = pd.read_csv("data/processed/full_dataset_for_dashboard.csv")
conn = sqlite3.connect("data/processed/trials.db")
df.to_sql("trials", conn, if_exists="replace", index=False)

query1 = """SELECT 
    "Therapeutic Area", 
    AVG("Probability of Success") AS avg_success_rate, 
    COUNT(*) AS trial_count
FROM trials
WHERE "Biomarker (Y/N)" = 'Y'
GROUP BY "Therapeutic Area";"""
print("Query 1: Avg success rate by area (biomarker trials only)")
print(pd.read_sql_query(query1, conn))
print()

query2 = """
SELECT "Trial ID" , "Therapeutic Area", "Phase","Composite Score"
FROM trials
Order by "Composite Score" DESC
LIMIT 10;"""
print("Query 2 : Top 10 trials by composite score")
print(pd.read_sql_query(query2,conn))
print()


query3 = """SELECT "Phase" , 
ROUND(AVG("Estimated Cost ($M)"), 1) AS avg_cost,
ROUND(AVG("Estimated Duration (months)"), 1) AS avg_duration
FROM trials
Group by "Phase";"""
print("Query 3: Average cost and duration by phase")
print(pd.read_sql_query(query3, conn))
print()

query4 = """SELECT "Therapeutic Area", "Selection Status",
Count(*) AS trial_count,
Round(SUM("Risk-Adjusted Value ($M)"),  1) AS Total_value
FROM trials
WHERE "Selection Status" IN ('Selected by Both',
'Optimized only', 'Naive only')
Group by "Therapeutic Area", "Selection Status"
Order BY "Therapeutic Area" ;"""

print("Query 4: Naive vs optimized value by therapeutic area")
print(pd.read_sql_query(query4, conn))
print()

query5 = """SELECT "Sponsor Priority Tier" , 
Round(AVG("Cost Efficiency") , 2) AS avg_cost_efficiency,
Round(AVG("Risk-Adjusted Value ($M)"), 1) AS avg_risk_adjusted_value
FROM trials
Group by "Sponsor Priority Tier"
Order by "Sponsor Priority Tier";"""
print("Query 5: Cost efficiency and value by sponsor priority tier")
print(pd.read_sql_query(query5, conn))
print()

conn.close()