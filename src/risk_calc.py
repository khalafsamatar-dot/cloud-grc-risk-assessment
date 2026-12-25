"""
Bayfront Ledger - risk calculator
Khalaf Samatar

Reads the risk register from data/risk_register.csv, checks the data,
scores each risk before and after controls, prints a report and a heat map,
and saves a clean CSV that Power BI or Tableau can load.

Run from the project folder:  python src/risk_calc.py
"""

import csv
import os
import sys

INPUT_FILE = os.path.join("data", "risk_register.csv")
OUTPUT_FILE = os.path.join("output", "risk_summary.csv")


# ---------- scoring ----------
def get_score(likelihood, impact):
    return likelihood * impact


def get_rating(score):
    if score >= 15:
        return "High"
    elif score >= 8:
        return "Medium"
    else:
        return "Low"


# ---------- loading + checking the data ----------
def check_value(value, field, risk_id):
    """Scores have to be whole numbers from 1 to 5."""
    try:
        number = int(value)
    except ValueError:
        raise ValueError(f"{risk_id}: {field} must be a number, got '{value}'")
    if number < 1 or number > 5:
        raise ValueError(f"{risk_id}: {field} must be 1-5, got {number}")
    return number


def load_risks(path):
    risks = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rid = row["risk_id"]
            for field in ["inherent_likelihood", "inherent_impact",
                          "residual_likelihood", "residual_impact"]:
                row[field] = check_value(row[field], field, rid)
            risks.append(row)
    if not risks:
        raise ValueError("risk register is empty")
    return risks


def score_risks(risks):
    for r in risks:
        r["inherent_score"] = get_score(r["inherent_likelihood"], r["inherent_impact"])
        r["inherent_rating"] = get_rating(r["inherent_score"])
        r["residual_score"] = get_score(r["residual_likelihood"], r["residual_impact"])
        r["residual_rating"] = get_rating(r["residual_score"])
        r["reduction"] = r["inherent_score"] - r["residual_score"]
        # a control should never make a risk worse
        if r["reduction"] < 0:
            print(f"warning: {r['risk_id']} residual score is higher than inherent")
    return sorted(risks, key=lambda r: r["inherent_score"], reverse=True)


# ---------- output ----------
def heat_map(risks, kind):
    """5x5 grid: likelihood down the side, impact across the top."""
    grid = {}
    for r in risks:
        key = (r[f"{kind}_likelihood"], r[f"{kind}_impact"])
        grid.setdefault(key, []).append(r["risk_id"])

    print(f"\n{kind.upper()} HEAT MAP  (L = likelihood, I = impact)")
    print("      " + " ".join(f"{'I=' + str(i):^7}" for i in range(1, 6)))
    for l in range(5, 0, -1):
        cells = []
        for i in range(1, 6):
            ids = ",".join(grid.get((l, i), []))
            cells.append(f"{ids:^7}" if ids else "   .   ")
        print(f" L={l} |" + "|".join(cells) + "|")


def print_report(risks):
    print("=" * 72)
    print(" BAYFRONT LEDGER | CLOUD RISK ASSESSMENT (NIST CSF 2.0)")
    print("=" * 72)
    print(f"{'ID':<4}{'Inherent':<16}{'Residual':<16}{'Owner':<24}Phase")
    print("-" * 72)
    for r in risks:
        before = f"{r['inherent_score']:>2} {r['inherent_rating']}"
        after = f"{r['residual_score']:>2} {r['residual_rating']}"
        print(f"{r['risk_id']:<4}{before:<16}{after:<16}{r['owner']:<24}{r['target_phase']}")

    total_before = sum(r["inherent_score"] for r in risks)
    total_after = sum(r["residual_score"] for r in risks)
    highs_before = sum(1 for r in risks if r["inherent_rating"] == "High")
    highs_after = sum(1 for r in risks if r["residual_rating"] == "High")
    print("-" * 72)
    print(f"Total risk score: {total_before} -> {total_after} "
          f"({(total_before - total_after) / total_before:.0%} lower)")
    print(f"High risks: {highs_before} -> {highs_after}")
    print(f"Fix first: {risks[0]['risk_id']} ({risks[0]['nist_function']}) - {risks[0]['control']}")

    heat_map(risks, "inherent")
    heat_map(risks, "residual")


def save_summary(risks, path):
    """One row per risk per stage, so a dashboard can compare before vs after."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["risk_id", "risk", "asset", "nist_function", "owner",
                         "target_phase", "stage", "likelihood", "impact", "score", "rating"])
        for r in risks:
            for stage in ["inherent", "residual"]:
                writer.writerow([r["risk_id"], r["risk"], r["asset"], r["nist_function"],
                                 r["owner"], r["target_phase"], stage.capitalize(),
                                 r[f"{stage}_likelihood"], r[f"{stage}_impact"],
                                 r[f"{stage}_score"], r[f"{stage}_rating"]])
    print(f"\nSaved dashboard data to {path}")


def main():
    try:
        risks = load_risks(INPUT_FILE)
    except (FileNotFoundError, ValueError, KeyError) as e:
        print(f"error loading risk register: {e}")
        sys.exit(1)
    risks = score_risks(risks)
    print_report(risks)
    save_summary(risks, OUTPUT_FILE)


if __name__ == "__main__":
    main()
