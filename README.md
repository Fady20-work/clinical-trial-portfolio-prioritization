# 🧬 Clinical Trial Portfolio Prioritization Model

**Author:** Fady Girbash
**LinkedIn:** [linkedin.com/in/fady-girbash](https://www.linkedin.com/in/fady-girbash)

## ⚠️ A Note on the Data
Every trial in this dataset is synthetic — generated in Python, not pulled from any real company or study. I anchored the cost, duration, and success-rate assumptions to published clinical development benchmarks (sources linked in the methodology section below), so the numbers behave realistically even though no single trial here is real. Built purely as a portfolio piece, with respect for the fact that real trial data is confidential.

## 📊 What This Project Actually Does
Pharma companies always have more trials they'd like to run than budget to fund them. I built this to explore that problem: a scoring model that ranks trials on cost, risk-adjusted value, and strategic fit, plus an optimization layer that finds the best combination of trials to fund under a fixed budget — rather than just picking the highest-ranked ones until the money runs out.

The headline result: under a $400M budget, the optimized selection beat the naive one by 10.2% in total value — and it got there by changing the funding decision on 16 of the 45 trial

## 🛠️ Tools I Used
- **Python** (Pandas, NumPy, SciPy) — building the dataset, the scoring model, and the optimization itself
- **SQL** (SQLite) — a handful of exploratory queries to double-check patterns in the data
- **Power BI** (DAX) — a 3-page interactive dashboard to actually explore the results
- **Git/GitHub** — version control

##  📁 How It's Organized

├── data/
│   ├── raw/                          # The generated trial dataset
│   └── processed/                    # Ranked, optimized, and sensitivity results
├── scripts/
│   ├── 00_generate_data.py           # Builds the 45 synthetic trials
│   ├── 01_scoring_model.py           # Weighted scoring logic
│   ├── 02_portfolio_optimization.py  # The budget-constrained optimizer
│   ├── 03_sql_analysis.py            # A few SQL queries on the results
│   └── 04_sensitivity_analysis.py    # Testing the model at different budget levels
├── dashboard/
│   └── Clinical_Trial_Portfolio_Dashboard.pbix
├── Screenshots/
└── README.md

## 🚀 Running It Yourself
```bash
python scripts/00_generate_data.py
python scripts/01_scoring_model.py
python scripts/02_portfolio_optimization.py
python scripts/03_sql_analysis.py
python scripts/04_sensitivity_analysis.py
# Then open dashboard/Clinical_Trial_Portfolio_Dashboard.pbix in Power BI Desktop
```

## 📈 How the Model Works

**The dataset:** 45 simulated trials spread across three therapeutic areas (Oncology, Cardiovascular, Diabetes) and three phases (I–III). Cost, duration, and success-rate ranges are based on real published benchmarks — not guessed. Each trial also has a biomarker flag (since biomarker-selected trials genuinely do succeed more often, according to published research) and a sponsor priority tier, representing how strategically important a trial is beyond pure numbers.

**Scoring each trial:** every trial gets ranked on a blended score, made up of:
- Risk-Adjusted Value (35%) — commercial value, discounted by the odds it actually succeeds
- Cost Efficiency (25%) — how much value you get per dollar spent
- Time-to-Market (15%) — shorter trials score better
- Strategic Fit (25%) — pulled from the sponsor priority tier

**Then, optimizing the portfolio:** rather than just funding trials in ranked order until the budget's gone, I used a mixed-integer optimization model (via SciPy) to find the actual best *combination* of trials for a given budget — and compared that against the simpler, naive approach.

## 💡 What I Found

1. **Ranking trials individually isn't the same as picking the best group of them.** For almost identical spend (~$399M either way), the optimized approach funded 35 trials instead of 29, and total value came out 10.2% higher.
2. **Flagship trials aren't necessarily the most efficient ones.** Tier 1 ("flagship") trials averaged lower cost efficiency (10.86) than Tier 3 ("exploratory") trials (15.69) — which suggests strategic priority and pure financial efficiency don't always point the same direction, and that's a real trade-off worth naming explicitly rather than assuming flagship = best.
3. **More budget helps, but less and less.** Going from $300M to $400M grew value by 12.2%, but the next $100M (to $500M) only added 8.7% more — a clear diminishing-returns pattern.
4. **The optimizer shifted money between therapeutic areas, not just between individual trials.** It pulled funding away from lower-yield Diabetes trials toward more efficient Oncology and Cardiovascular ones.

## 📊 Inside the Dashboard
**Page 1 — Overview:** the headline numbers, naive vs. optimized comparison, and portfolio composition, with a filter to switch between views.
**Page 2 — Selection Detail:** a cost-vs-value scatter plot (bubble size = commercial potential) plus a full sortable table of all 45 trials.
**Page 3 — Budget Sensitivity:** what happens to the optimal portfolio at $300M, $400M, and $500M budgets, and the diminishing-returns pattern that shows up.

## 🧠 What This Project Demonstrates
**Technical:** Python data pipelines, weighted scoring models, mixed-integer optimization, SQL, multi-page interactive Power BI dashboards with DAX, Git/GitHub.
**Analytical/business:** building a defensible decision-support framework, risk-adjusted valuation, resource allocation under real constraints, sensitivity testing, and being upfront about assumptions rather than hiding them.

## 📸 Screenshots
See `/Screenshots` for the three dashboard pages.

**Status:** ✅ Complete | **Last updated:** July 2026
