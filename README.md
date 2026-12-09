# Credit Analysis System

Credit risk analysis and policy simulation using SQL, Python, and an interactive Streamlit dashboard.

## Project Overview

This project explores how credit policies affect portfolio default rates and customer approval volume.

Using a synthetic credit dataset, it analyzes risk across income brackets, credit score bands, acquisition channels, and product types. It also demonstrates classification models and retrospective simulations of credit score thresholds.

The business objective is to identify opportunities to reduce credit risk while limiting unnecessary customer rejection.

This is an educational portfolio project. It is not a production credit decision system.

## Business Questions

- Which income brackets and credit score bands have higher observed default rates?
- How does default behavior vary by acquisition channel and product?
- What happens to approval volume when the minimum credit score increases?
- How much does the observed default rate change under each policy scenario?
- What additional information is required to evaluate customer profitability?

## Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Data analysis | Python, pandas, NumPy | Data preparation and aggregation |
| Statistical modeling | scikit-learn | Logistic regression and random forest examples |
| Visualization | Matplotlib, Seaborn | Exploratory charts |
| Dashboard | Streamlit | Interactive portfolio exploration |
| Query analysis | SQL | Segment-level risk analysis |
| Notebooks | Jupyter | Reproducible analytical workflow |

Dependencies are listed in `requirements.txt`.

## Repository Structure

The intended repository structure is:

```text
Credit-Analysis-System/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── app.py
├── data/
│   ├── raw/
│   │   └── credit_data.csv
│   └── processed/
│       └── clean_credit_data.csv
├── src/
│   ├── __init__.py
│   ├── data_processing.py
│   ├── utils.py
│   ├── feature_engineering.py
│   ├── modeling.py
│   └── simulation.py
├── sql/
│   └── analysis_queries.sql
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_modeling.ipynb
│   ├── 04_scenario_simulation.ipynb
│   └── 05_dashboard.py
└── reports/
    └── executive_summary.md
```

Confirm that these files exist before running the complete workflow. The root-level `app.py` is the primary application entry point. Its available features depend on the version committed to the repository.

## Dataset

The data generation script creates 25,000 synthetic customer records by default, using a fixed random seed for reproducibility.

The dataset does not contain real customer information and is not a representative sample of a financial institution.

### Data Dictionary

| Field | Description |
|-------|-------------|
| `customer_id` | Synthetic customer identifier |
| `age` | Customer age in years |
| `income` | Monthly income in BRL |
| `income_bracket` | Monthly income category |
| `credit_score` | Synthetic credit score ranging from 300 to 850 |
| `score_bracket` | Credit score category |
| `channel` | Acquisition channel |
| `product_type` | Credit product category |
| `loan_amount` | Synthetic loan amount in BRL |
| `loan_term` | Loan term in months |
| `employment` | Employment status |
| `default` | Synthetic binary outcome: 1 for default, 0 otherwise |
| `application_date` | Synthetic application date |

The generator assigns a higher default probability to selected characteristics, including lower income, lower credit scores, and unemployment. Consequently, observed patterns partly reflect the assumptions used to generate the data.

### Target Definition

The `default` field is a simulated binary outcome.

The current dataset does not include days past due, repayment histories, or a defined default observation horizon. It therefore supports analysis of simulated default rates, not validated 30-, 60-, or 90-day delinquency rates.

## Installation

### Prerequisites

- Python 3 with a version compatible with the dependencies
- Git
- A terminal
- VS Code or another editor, optionally

The local development environment uses Python 3.13. Compatibility with other Python versions has not been independently tested.

### Clone the Repository

```bash
git clone https://github.com/JCmamoa/Credit-analysis-System.git
cd Credit-analysis-System
```

### Create a Virtual Environment

On Debian or another Linux distribution:

```bash
python3 -m venv venv
source venv/bin/activate
```

If virtual environment support is unavailable on Debian:

```bash
sudo apt update
sudo apt install python3-venv
```

### Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the Project

Run the following commands from the repository root with the virtual environment activated.

### 1. Generate the Synthetic Dataset

```bash
python src/data_processing.py
```

Expected output:

```text
data/raw/credit_data.csv
```

If `src/data_processing.py` is missing, restore the data generation script before continuing.

### 2. Run the Analytical Notebooks

```bash
python -m jupyter lab
```

Execute the notebooks in this order:

1. `01_eda.ipynb`: portfolio exploration and segment comparisons.
2. `02_feature_engineering.ipynb`: feature creation and processed data export.
3. `03_modeling.ipynb`: classification model training and evaluation.
4. `04_scenario_simulation.ipynb`: retrospective credit policy comparisons.

The supplied notebooks use paths relative to the `notebooks/` directory. If a dataset cannot be found, check the notebook working directory.

The feature engineering notebook produces:

```text
data/processed/clean_credit_data.csv
```

### 3. Launch the Application

```bash
python -m streamlit run app.py
```

Open the local address displayed in the terminal.

The latest troubleshooting version of `app.py` displays a basic portfolio preview and an overall default-rate metric. The earlier dashboard implementation includes filters, charts, and score-cutoff comparisons.

### 4. Optional Dashboard Entry Point

If the original dashboard file is available:

```bash
python -m streamlit run notebooks/05_dashboard.py
```

This version requires the processed dataset.

## Analytical Methodology

### Exploratory Analysis

Compare customer counts and observed default rates by:

- Income bracket
- Credit score band
- Acquisition channel
- Product type
- Employment status
- Selected combinations of segments

Segment comparisons should include sample sizes. Small groups should not be interpreted as reliable evidence without additional uncertainty analysis.

### Feature Engineering

The supplied examples create age groups, a loan-to-income measure, categorical encodings, and a rule-based risk flag.

The feature named `dti_ratio` is calculated as:

```text
loan_amount / monthly_income
```

This is a loan-principal-to-monthly-income measure, not a conventional debt-to-income ratio. It does not measure monthly debt payments or total existing debt obligations.

For a stronger modeling workflow, categorical preprocessing should be fitted within the training pipeline rather than performed globally before evaluation.

### Classification Models

The modeling examples compare:

- Logistic regression
- Random forest classification

The supplied evaluation includes ROC-AUC, classification reports, and feature importance.

Recommended improvements include numerical scaling for logistic regression, one-hot encoding for nominal categories, temporal validation, and probability calibration.

Class-weighted model outputs should not automatically be treated as calibrated probabilities of default.

### Policy Simulation

Score-cutoff simulations retain records that satisfy a proposed minimum credit score and compare them with a defined baseline.

These simulations are retrospective portfolio filters. They do not establish a causal effect of changing a lending policy.

The baseline must remain consistent across scenarios. Comparing a cutoff against 300 is different from comparing it against an existing policy of 500.

## Metrics and Interpretation

### Approval Rate

```text
retained_customers / baseline_customers
```

This is a simulated retention or approval measure within the available dataset, not a measured production approval rate.

### Observed Default Rate

```text
defaulted_customers / retained_customers
```

### Volume Reduction

```text
1 - retained_customers / baseline_customers
```

### Default-Rate Reduction in Percentage Points

```text
(baseline_default_rate - scenario_default_rate) × 100
```

Some supplied code labels this result as `default_reduction_pct`. It represents percentage points, not a relative percentage reduction.

### Relative Default-Rate Reduction

```text
(baseline_default_rate - scenario_default_rate)
÷ baseline_default_rate × 100
```

This calculation requires a nonzero baseline default rate.

For example, a decrease from 20% to 16% is a reduction of 4 percentage points or 20% relative to the baseline.

## Profitability Assessment

Reducing the default rate does not necessarily increase portfolio profit.

The current implementation compares risk and customer volume. It does not yet demonstrate that a policy preserves profitable customers.

A profitability extension would require:

- Interest and fee revenue
- Funding costs
- Acquisition and servicing costs
- Exposure at default
- Loss given default
- Repayment timing and recoveries

An illustrative evaluation framework is:

```text
Expected contribution =
Expected revenue
- Funding costs
- Operating costs
- Expected credit loss
```

All components must use compatible units and time horizons. Until these inputs are available, policy findings should be presented as risk-volume trade-offs rather than proven profit improvements.

## Results and Reporting

All reported results must be generated from an executed workflow.

No fixed score cutoff is recommended without measured results and an explicit business objective.

The previously drafted numerical claims should not be treated as validated findings. Replace them in notebooks and reports with computed outputs before presenting the repository to recruiters.

A scenario comparison should report:

- Baseline policy
- Proposed policy
- Retained customer count
- Approval or retention rate
- Observed default rate
- Default-rate change in percentage points
- Relative default-rate change
- Profitability impact, when available

## SQL Analysis

`sql/analysis_queries.sql` contains segment-level aggregation examples.

Before executing the queries:

1. Load the CSV into a table named `credit_data`.
2. Check column types.
3. Confirm compatibility with the selected database engine.
4. Quote or rename `default` if the engine treats it as a reserved keyword.

The supplied queries are examples, not a complete database ingestion pipeline.

## Recruiter Demonstration

Suggested walkthrough:

1. Explain the business objective and synthetic data assumptions.
2. Show portfolio default rates by segment.
3. Present classification metrics from executed notebooks.
4. Compare score-cutoff scenarios using a consistent baseline.
5. Explain the difference between percentage-point and relative changes.
6. Discuss the additional data required to optimize profitability.

### Repository

https://github.com/JCmamoa/Credit-analysis-System

### Live Demonstration

No public deployment URL has been provided. Add the verified application URL after deployment.

### Supporting Report

See `reports/executive_summary.md`. Ensure its conclusions match executed results before sharing it.

## Troubleshooting

### Import Error: `No module named 'src.utils'`

Confirm that the following files exist:

```text
src/__init__.py
src/utils.py
src/simulation.py
```

Test the imports using the project environment:

```bash
python -c 'from src.utils import load_data; from src.simulation import simulate_score_cutoff; print("Imports successful")'
```

Do not delete the `src/` directory to resolve import errors. Inspect the files and the full traceback first.

### Dataset Not Found

Generate the raw dataset and execute the feature engineering notebook if the application requires processed data.

### Empty Filtered Portfolio

A policy may retain no customers. The dashboard should handle this condition explicitly rather than converting missing averages to integers or displaying invalid metrics.

## Limitations

- Synthetic data only.
- No validated default observation horizon.
- No repayment-level delinquency measurements.
- No implemented customer profitability model.
- No causal policy evaluation.
- No production monitoring or deployment validation.
- No completed fairness assessment.
- No independently verified performance results.

## Future Improvements

- Add repayment histories and delinquency horizons.
- Implement preprocessing within model pipelines.
- Add temporal validation and probability calibration.
- Introduce profit-aware policy simulations.
- Add confidence intervals for segment-level metrics.
- Implement automated tests and data quality checks.
- Add monitoring for model drift and segment outcomes.
- Complete a documented fairness assessment.
- Deploy and verify a public demonstration.

## License

This project is distributed under the MIT License. See `LICENSE` for the applicable terms.
