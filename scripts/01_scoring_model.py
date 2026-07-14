import pandas as pd

df = pd.read_csv("data/raw/clinical_trial_dataset.csv")

print(df.shape)
print(df.head())

df["Risk-Adjusted Value ($M)"] = df["Projected Commercial Value ($M)"] * df["Probability of Success"]

df["Cost Efficiency"]  = df["Risk-Adjusted Value ($M)"] / df["Estimated Cost ($M)"]

df["Time Score"] = 1 - (df["Estimated Duration (months)"] / df["Estimated Duration (months)"].max())

df["Strategic Fit Score"] = (4 - df["Sponsor Priority Tier"]) / 3

df["Composite Score"] = (
    0.35 * (df["Risk-Adjusted Value ($M)"]/df["Risk-Adjusted Value ($M)"].max()) +
    0.25 * (df["Cost Efficiency"]/df["Cost Efficiency"].max()) +
    0.15 * df["Time Score"] +
    0.25 * df["Strategic Fit Score"]
    )

df_ranked = df.sort_values("Composite Score" , ascending=False). reset_index(drop=True)

df_ranked.to_csv("data/processed/ranked_trials.csv", index=False)