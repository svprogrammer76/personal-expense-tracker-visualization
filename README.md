# Personal Expense Tracker with Data Visualization

A beginner-friendly Python project that turns manual or synthetic expense records into category, monthly, payment-method, and daily spending insights. It uses local CSV files and creates static charts and reports; it does not connect to a bank.

## Problem and value
Tracking spending in a spreadsheet or by memory makes it hard to see patterns. This project cleans transaction records, totals spending by category and month, and summarizes payment methods so students, families, employees, freelancers, and small organizations can review budgets and identify areas to investigate. Technically, it reads CSV rows, validates dates and positive amounts, aggregates records, and exports charts and summaries.

**Workflow:** entry/CSV → validation and cleaning → category/month/payment aggregation → charts → CSV and text report.

## Features
- Creates 180 deterministic synthetic expense records when `data/expenses.csv` is absent.
- Reads and validates manual CSV data; malformed or non-positive records are skipped.
- Exports category, monthly, and payment summaries to `outputs/`.
- Creates category bar, monthly line, payment pie, and daily trend charts in `images/`.
- Writes total, average daily spending over the dataset's calendar span, and top category to `reports/summary.txt`.

## Tech choices
- **Easy:** Python `csv` and `matplotlib`, local files (this project); approachable output with no database.
- **Intermediate:** pandas, NumPy, seaborn, notebooks for faster analysis and richer exploration.
- **Advanced:** Streamlit dashboard, SQLite storage, validation tests, and scheduled reports.

## Structure
```text
 data/       source expense CSV
 src/        reusable analysis code
 outputs/    aggregated CSV summaries
 images/     generated PNG charts
 reports/    text summary
 notebooks/  space for exploration notebooks
 docs/       project notes
 main.py     entry point
 requirements.txt
```

## Setup and run
Python 3.10+ is recommended. Windows PowerShell:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```
macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

The first run creates `data/expenses.csv`. Edit it to enter expenses manually; keep these headers: `date,category,amount,payment_method,description`, with dates in `YYYY-MM-DD` format and positive amounts. Run again to refresh outputs. Amounts are currency-neutral; choose one currency consistently.

## Example output
Exact figures depend on the CSV. The report prints transaction count, skipped rows, total spending, average daily spending, highest category, and month totals. Generated files include `outputs/category_summary.csv`, `outputs/monthly_summary.csv`, `outputs/payment_summary.csv`, four chart PNGs, and `reports/summary.txt`.

## Screenshots
Capture the terminal after `python main.py`, the CSV preview, each chart, report summary, and repository page after publishing. Add screenshots to a tracked `screenshots/` directory if desired.

## Learning outcomes
CSV I/O, validation, dates, dictionaries and aggregation, modular Python, Matplotlib, report generation, virtual environments, and Git version control.

## Implementation roadmap
1. Setup Python and a virtual environment; verify the interpreter.
2. Create project folders; keep source, data, and artifacts separate.
3. Add expense rows; use consistent dates and category labels.
4. Load CSV; handle encoding and headers.
5. Clean rows; reject bad dates and non-positive values.
6. Aggregate by category; compare totals.
7. Aggregate by month; sort month keys chronologically.
8. Plot all views; label axes and save images.
9. Write CSV and text reports; check totals against source data.
10. Publish code and selected sample outputs to GitHub.

## GitHub publishing
Suggested repository: `personal-expense-tracker-visualization`. Description: “Python CSV expense tracker with spending analysis, charts, and report generation.” Suggested topics: `python`, `data-analysis`, `matplotlib`, `expense-tracker`, `csv`, `personal-finance`.
```bash
git init
git add .
git commit -m "Build expense tracker analysis and visualizations"
git branch -M main
git remote add origin https://github.com/<username>/personal-expense-tracker-visualization.git
git push -u origin main
```
Commit in milestones, for example `Add synthetic expense dataset`, `Add category and monthly analysis`, and `Document setup and results`. Include charts and a small synthetic dataset; never publish private financial records.

## Six-day proof plan
| Day | Work and commit | Evidence |
|---|---|---|
| 1 | Setup and folders — `Set up project structure` | folder and environment |
| 2 | Sample CSV — `Add sample expense data` | CSV preview |
| 3 | Cleaning and totals — `Analyze expense records` | terminal output |
| 4 | Category and payment charts — `Add category visualizations` | bar and pie charts |
| 5 | Monthly and daily charts — `Add spending trends` | line charts |
| 6 | Report and docs — `Document project usage` | report and repository |

## Interview preparation
1. **Explain your project.** I built a Python expense analysis tool that accepts CSV transactions, validates them, summarizes spending by category, month, and payment method, and generates charts and a text report. The sample records are synthetic and reproducible.
2. What problem does it solve? It makes spending patterns easier to inspect than manually totaling rows.
3. How do you clean data? I parse ISO dates, normalize labels, parse numeric amounts, and skip invalid or non-positive rows.
4. How are monthly totals calculated? Each valid transaction is keyed by its `YYYY-MM` month and its amount is accumulated.
5. Why use CSV? It is transparent, easy to edit, and works without a banking integration or database.
6. What does average daily spending mean here? Total spending divided by calendar days from the earliest through latest transaction, including days with no purchase.
7. How could you test it? Unit-test validation, aggregation totals, empty files, and malformed records with temporary CSV fixtures.
8. How would you extend it? Add budgets, recurring transactions, SQLite, currency configuration, and a Streamlit interface.
9. What is a limitation? CSV input requires manual upkeep and this version does not connect to financial institutions.
10. How do you keep private data safe? Use synthetic examples for public demos and keep personal data out of Git.

**HR explanation:** I chose a practical everyday problem and built a complete, reproducible Python workflow from raw records to clear reports. It demonstrates data handling, analysis, visualization, and documentation.

**Technical explanation:** The entry point creates a deterministic sample CSV if needed, parses and validates each row, aggregates totals with dictionaries, saves CSV outputs, renders four Matplotlib charts using a non-interactive backend, and writes a concise summary report.

## Architecture and data flow
```text
CSV expense entries
        ↓
CSV reader → date/amount/label validation → clean transactions
        ↓
category totals | month totals | payment totals | daily totals
        ↓
PNG charts + aggregate CSV files + human-readable report
```
Input fields are date, category, amount, payment method, and description. A next version could add income and a monthly budget; this version reports spending and does not infer savings without income data.

## Beginner implementation phases
| Phase | What and why | Expected output | Common mistake |
|---|---|---|---|
| 1. Setup | Install Python and create a virtual environment to isolate dependencies. | Working Python environment | Installing packages into a different Python interpreter |
| 2. Folders | Keep data, source, charts, and reports in separate locations. | Readable project layout | Saving outputs beside source without organization |
| 3. CSV | Use the documented header and enter consistent records. | `data/expenses.csv` | Misspelled column names or mixed currencies |
| 4. Load | Read the CSV using its header. | Raw transaction rows | Opening a CSV in the wrong encoding or folder |
| 5. Clean | Parse ISO dates, positive amounts, and normalized labels. | Valid transactions plus skipped count | Treating invalid text as numeric or accepting zero/negative spending |
| 6. Category analysis | Add amounts by category to find large totals. | Category summary CSV and bar chart | Comparing category spellings as separate labels |
| 7. Monthly analysis | Group by year-month and sort chronologically. | Monthly summary and trend | Sorting month names alphabetically |
| 8. Visualize | Label axes and save charts for sharing. | Four PNG images | Forgetting to save or label units |
| 9. Report | Summarize totals and insight in a readable file. | `reports/summary.txt` | Calling spending “savings” without income data |
| 10. GitHub | Commit source and synthetic examples, then push to a repository. | Reproducible public project | Committing private transaction data or a virtual environment |
```

## Stack options
| Option | Tools | Difficulty | Expected output |
|---|---|---|---|
| A — Easy (selected) | Python CSV, datetime, Matplotlib | Beginner | CSV summaries, static charts, text report |
| B — Intermediate | pandas, NumPy, seaborn, Jupyter | Intermediate | DataFrames, richer analysis, exploratory notebooks |
| C — Advanced | Streamlit, SQLite, pandas, automated scheduling | Advanced | Interactive dashboard and persistent transaction store |

The easy option is best for a first course project because it is executable with a small dependency set while still showing the complete data workflow.
