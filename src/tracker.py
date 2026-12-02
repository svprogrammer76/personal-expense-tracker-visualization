"""Personal expense tracker: generate sample data, analyze it, and save charts/reports."""
from pathlib import Path
import csv
from datetime import date, timedelta
from collections import defaultdict, Counter
import random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "expenses.csv"
OUT = ROOT / "outputs"
IMAGES = ROOT / "images"
REPORTS = ROOT / "reports"
FIELDS = ["date", "category", "amount", "payment_method", "description"]


def create_sample_data(path=DATA):
    """Create reproducible synthetic transactions when no CSV exists."""
    if path.exists():
        return False
    random.seed(17)
    categories = {"Food": (120, 900), "Transport": (40, 450), "Shopping": (250, 2600),
                  "Bills": (500, 3400), "Health": (100, 1800), "Education": (200, 2200), "Entertainment": (150, 1300)}
    methods = ["UPI", "Cash", "Card"]
    start = date(2025, 1, 1)
    rows = []
    for i in range(180):
        day = start + timedelta(days=random.randrange(0, 181))
        cat = random.choice(list(categories))
        low, high = categories[cat]
        rows.append({"date": day.isoformat(), "category": cat,
                     "amount": f"{random.randint(low, high)}.00", "payment_method": random.choice(methods),
                     "description": f"Sample {cat.lower()} purchase {i+1}"})
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS); writer.writeheader(); writer.writerows(rows)
    return True


def load_and_clean(path=DATA):
    """Validate rows, parse dates, normalize labels, and skip invalid transactions."""
    clean, skipped = [], 0
    with path.open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            try:
                when = date.fromisoformat(row["date"].strip())
                amount = float(row["amount"].replace(",", "").strip())
                category = row["category"].strip().title()
                method = row["payment_method"].strip().title()
                if amount <= 0 or not category or not method:
                    raise ValueError("invalid value")
                clean.append({"date": when, "category": category, "amount": amount,
                              "payment_method": method, "description": row.get("description", "").strip()})
            except (ValueError, KeyError, AttributeError):
                skipped += 1
    if not clean:
        raise ValueError("No valid expenses found in data/expenses.csv")
    return clean, skipped


def write_csv(path, headers, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f); writer.writerow(headers); writer.writerows(rows)


def analyze(rows, skipped=0):
    OUT.mkdir(exist_ok=True); IMAGES.mkdir(exist_ok=True); REPORTS.mkdir(exist_ok=True)
    category = defaultdict(float); monthly = defaultdict(float); payment = defaultdict(float); daily = defaultdict(float)
    for r in rows:
        category[r["category"]] += r["amount"]
        monthly[r["date"].strftime("%Y-%m")] += r["amount"]
        payment[r["payment_method"]] += r["amount"]
        daily[r["date"]] += r["amount"]
    total = sum(r["amount"] for r in rows)
    active_days = max((max(daily) - min(daily)).days + 1, 1)
    peak = max(category, key=category.get)
    write_csv(OUT / "category_summary.csv", ["category", "total_amount"],
              [(k, f"{v:.2f}") for k, v in sorted(category.items(), key=lambda x: -x[1])])
    write_csv(OUT / "monthly_summary.csv", ["month", "total_amount"], [(k, f"{monthly[k]:.2f}") for k in sorted(monthly)])
    write_csv(OUT / "payment_summary.csv", ["payment_method", "total_amount"],
              [(k, f"{v:.2f}") for k, v in sorted(payment.items(), key=lambda x: -x[1])])
    # Category bar
    fig, ax = plt.subplots(figsize=(9, 5)); keys = sorted(category, key=category.get, reverse=True)
    ax.bar(keys, [category[k] for k in keys], color="#3b82f6"); ax.set(title="Spending by Category", ylabel="Amount")
    ax.tick_params(axis="x", rotation=25); fig.tight_layout(); fig.savefig(IMAGES / "category_spending.png", dpi=150); plt.close(fig)
    # Monthly line
    fig, ax = plt.subplots(figsize=(9, 5)); months = sorted(monthly)
    ax.plot(months, [monthly[m] for m in months], marker="o", color="#0f766e"); ax.set(title="Monthly Spending Trend", ylabel="Amount", xlabel="Month")
    ax.tick_params(axis="x", rotation=25); ax.grid(alpha=.25); fig.tight_layout(); fig.savefig(IMAGES / "monthly_trend.png", dpi=150); plt.close(fig)
    # Payment pie
    fig, ax = plt.subplots(figsize=(7, 6)); ax.pie(payment.values(), labels=payment.keys(), autopct="%1.1f%%", startangle=90)
    ax.set_title("Spending by Payment Method"); fig.tight_layout(); fig.savefig(IMAGES / "payment_methods.png", dpi=150); plt.close(fig)
    # Daily trend
    fig, ax = plt.subplots(figsize=(10, 5)); days = sorted(daily)
    ax.plot(days, [daily[d] for d in days], color="#7c3aed", linewidth=1.5); ax.set(title="Daily Spending Trend", ylabel="Amount", xlabel="Date")
    ax.grid(alpha=.25); fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(IMAGES / "daily_trend.png", dpi=150); plt.close(fig)
    text = ("PERSONAL EXPENSE TRACKER - SUMMARY\n" + "=" * 38 +
            f"\nTransactions analyzed: {len(rows)}\nInvalid rows skipped: {skipped}\nTotal spending: {total:,.2f}\n"
            f"Average daily spending (calendar span): {total/active_days:,.2f}\nHighest category: {peak} ({category[peak]:,.2f})\n"
            f"Months covered: {len(monthly)}\n\nMonthly totals:\n" + "".join(f"  {m}: {monthly[m]:,.2f}\n" for m in sorted(monthly)) +
            "\nInsight: " + peak + " is the largest spending category in this dataset.\n")
    (REPORTS / "summary.txt").write_text(text, encoding="utf-8")
    print(text)
    print(f"Saved summaries to {OUT}, charts to {IMAGES}, and report to {REPORTS}.")


def main():
    created = create_sample_data()
    print("Created reproducible sample dataset." if created else f"Using existing dataset: {DATA}")
    rows, skipped = load_and_clean()
    print(f"Loaded {len(rows)} valid transactions; skipped {skipped} invalid rows.\n")
    analyze(rows, skipped)

if __name__ == "__main__":
    main()

