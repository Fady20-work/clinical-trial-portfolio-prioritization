import pandas as pd
import numpy as np

np.random.seed(40)
N_TRIALS = 45
THERAPEUTIC_AREAS = ["Oncology", "Cardiovascular", "Diabetes"]
PHASES = ["Phase I", "Phase II", "Phase III"]

COST_RANGES = {
    "Phase I" : (2,5) ,
    "Phase II" : (10,20),
    "Phase III" : (25,60)
}

DURATION_RANGES = {
    "Phase I" : (6,12) ,
    "Phase II" : (12,24),
    "Phase III" : (24,48)
}

SUCCESS_RANGES = {
    "Phase I" : (0.6,0.7) ,
    "Phase II" : (0.3,0.4),
    "Phase III" : (0.5,0.6)
}

BIOMARKER_PREVALENCE = {
    "Oncology" : 0.6 ,
    "Cardiovascular" : 0.2,
    "Diabetes" : 0.25
}
# Illustrative commercial value ranges ($M), by therapeutic area
COMMERCIAL_VALUE_RANGES = {
    "Oncology" : (100, 350),
    "Cardiovascular" : (80, 250),
    "Diabetes" : (60, 200)
}

Trials = []

for i in range(1 , N_TRIALS + 1):
    area = np.random.choice (THERAPEUTIC_AREAS , p = [0.4 , 0.3 , 0.3])
# Illustrative phases percentages
    phase = np.random.choice (PHASES , p = [0.23, 0.43, 0.34])
    cost = np.random.uniform(*COST_RANGES[phase])
    duration = np.random.randint(*DURATION_RANGES[phase])
    base_success = np.random.uniform(*SUCCESS_RANGES[phase])
    if area == "Oncology":
        base_success *= 0.6
    has_biomarker = np.random.random() < BIOMARKER_PREVALENCE[area]
    if has_biomarker:
        base_success = min(base_success * 1.7 , 0.75)
# randomly picks 1, 2, or 3, with 20% chance of Tier 1 (flagship), 50% chance of Tier 2 (standard), 30% chance of Tier 3 (exploratory) — fewer flagship trials than standard ones
    sponsor_tier = np.random.choice([1,2,3] , p = [0.2, 0.5, 0.3])
    commercial_value = np.random.uniform(*COMMERCIAL_VALUE_RANGES[area])

    Trials.append({
        "Trial ID": f"T{i:02d}",
        "Therapeutic Area": area,
        "Phase": phase,
        "Biomarker (Y/N)": "Y" if has_biomarker else "N",
        "Sponsor Priority Tier": sponsor_tier,
        "Estimated Cost ($M)": round(cost, 1),
        "Estimated Duration (months)": duration,
        "Probability of Success": round(base_success, 2),
        "Projected Commercial Value ($M)": round(commercial_value, 1),
    })

df = pd.DataFrame(Trials)
df.to_csv("data/raw/clinical_trial_dataset.csv", index=False)
print(f"Generated {len(df)} trials.")
print(df.head(10))

