from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main():
    rng = np.random.default_rng(47)
    n = 800
    dept = rng.choice(["Engineering", "Sales", "Operations", "Support", "Finance"], n)
    tenure = rng.integers(1, 121, n)
    satisfaction = rng.integers(1, 6, n)
    overtime = rng.choice(["No", "Yes"], n, p=[.72, .28])
    logit = -2.2 + .42 * (satisfaction <= 2) + .55 * (overtime == "Yes") - .012 * tenure
    p = 1 / (1 + np.exp(-logit))
    df = pd.DataFrame({"department": dept, "tenure_months": tenure, "satisfaction_score": satisfaction, "overtime": overtime, "attrition": rng.random(n) < p})
    df["tenure_band"] = pd.cut(df.tenure_months, [0, 12, 36, 60, 120], labels=["0-12", "13-36", "37-60", "61-120"])
    team = df.groupby("department", as_index=False).agg(employees=("attrition", "size"), attrition_rate=("attrition", "mean"), avg_tenure_months=("tenure_months", "mean"), avg_satisfaction=("satisfaction_score", "mean"))
    tenure_summary = df.groupby("tenure_band", observed=True, as_index=False).agg(employees=("attrition", "size"), attrition_rate=("attrition", "mean"))
    OUT.mkdir(exist_ok=True)
    team.to_csv(OUT / "department_summary.csv", index=False)
    tenure_summary.to_csv(OUT / "tenure_summary.csv", index=False)
    ax = team.sort_values("attrition_rate").plot.barh(x="department", y="attrition_rate", legend=False, title="Attrition rate by department (synthetic)", color="#e15759")
    ax.set_xlabel("Attrition rate")
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "attrition_by_department.png", dpi=150)
    plt.close(ax.figure)
    print(f"Synthetic employees: {len(df)}; overall attrition: {df.attrition.mean():.1%}")
    print(team.to_string(index=False))


if __name__ == "__main__":
    main()
