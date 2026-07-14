import pandas as pd

df = pd.read_csv("data/processed/ranked_trials.csv")
print(df.shape)

BUDGET = 400  # $M — illustrative constraint

naive_selection = []
running_cost = 0

for _, row in df.iterrows():
    if running_cost + row["Estimated Cost ($M)"] <= BUDGET:
        naive_selection.append(row["Trial ID"])
        running_cost += row["Estimated Cost ($M)"]

print(f"Naive selection: {len(naive_selection)} trials, ${running_cost:.1f}M spent")

from scipy.optimize import milp , LinearConstraint , Bounds
import numpy as np

costs = df["Estimated Cost ($M)"].values
values = df["Risk-Adjusted Value ($M)"].values
n = len(df)

c = -values  # We want to maximize value, so minimize negative value

constraints = LinearConstraint(costs, -np.inf, BUDGET)

integrality = np.ones(n)
bounds = Bounds(0, 1)

result = milp(c=c, constraints=constraints, integrality=integrality, bounds=bounds)

selected_mask = result.x.round().astype(bool)

optimized_selection = df[selected_mask]

print(f"Optimized selection: {len(optimized_selection)} trials, "
      f"${optimized_selection['Estimated Cost ($M)'].sum():.1f}M spent, "
      f"total risk-adjusted value = {optimized_selection['Risk-Adjusted Value ($M)'].sum():.1f}")

naive_value = df[df["Trial ID"].isin(naive_selection)]["Risk-Adjusted Value ($M)"].sum()
print(f"Naive selection total risk-adjusted value = {naive_value:.1f}")

naive_ids = set(naive_selection)
optimized_ids = set(optimized_selection["Trial ID"])

only_in_naive = naive_ids - optimized_ids
only_in_optimized = optimized_ids - naive_ids

print(f"Trials dropped by optimization: {len(only_in_naive)} -> {sorted(only_in_naive)}")
print(f"Trials added by optimization: {len(only_in_optimized)} -> {sorted(only_in_optimized)}")

optimized_selection.to_csv("data/processed/optimized_portfolio.csv", index=False)

def get_status(trial_id):
    in_naive = trial_id in naive_ids
    in_optimized = trial_id in optimized_ids
    if in_naive and in_optimized:
        return "Selected by Both"
    elif in_naive:
        return "Naive only"
    elif in_optimized:
        return "Optimized only"
    else:
        return "Not selected"

df["Selection Status"] = df["Trial ID"].apply(get_status)
df.to_csv("data/processed/full_dataset_for_dashboard.csv", index = False)
print(df["Selection Status"].value_counts())