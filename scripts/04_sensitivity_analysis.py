import pandas as pd
from scipy.optimize import milp, LinearConstraint, Bounds
import numpy as np

df = pd.read_csv("data/processed/ranked_trials.csv")

costs = df["Estimated Cost ($M)"].values
values = df["Risk-Adjusted Value ($M)"].values
n = len(df)
c = -values

budget_scenarios = [300, 400, 500]
results = []

for budget in budget_scenarios:
    constraints = LinearConstraint(costs, -np.inf, budget)
    integrality = np.ones(n)
    bounds = Bounds(0, 1)
    result = milp(c=c, constraints=constraints, integrality=integrality, bounds=bounds)
    selected_mask = result.x.round().astype(bool)
    selected = df[selected_mask]

    results.append({
        "Budget ($M)": budget,
        "Trials Funded": len(selected),
        "Total Cost ($M)": round(selected["Estimated Cost ($M)"].sum(), 1),
        "Total Risk-Adjusted Value ($M)": round(selected["Risk-Adjusted Value ($M)"].sum(), 1)
    })

sensitivity_df = pd.DataFrame(results)
sensitivity_df["Marginal Value ($M)"] = sensitivity_df["Total Risk-Adjusted Value ($M)"].diff()
sensitivity_df["Marginal Value (%)"] = sensitivity_df["Total Risk-Adjusted Value ($M)"].pct_change() * 100

print(sensitivity_df)
sensitivity_df.to_csv("data/processed/sensitivity_analysis.csv", index=False)