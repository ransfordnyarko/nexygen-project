# Nexygen Energy — Carbon Emissions Forecasting

A time-series machine learning solution for projecting Scope 1 and Scope 2 greenhouse gas emissions to support Nexygen Energy's net-zero strategy, ESG reporting obligations, and long-term operational planning.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Business Problem](#business-problem)
- [What Are Scope 1 & 2 Emissions?](#what-are-scope-1--2-emissions)
- [Why This Project Matters](#why-this-project-matters)
- [Dataset](#dataset)
- [Project Structure](#project-structure)
- [Methodology](#methodology)
- [Models Used](#models-used)
- [Evaluation Metrics](#evaluation-metrics)
- [Getting Started](#getting-started)
- [Dependencies](#dependencies)

---

## Project Overview

As Nexygen Energy expanded its renewable energy portfolio, it became clear that tracking historical emissions data alone was insufficient. Meeting modern sustainability commitments requires the ability to look ahead — to model where emissions are heading and whether current reduction strategies will be enough.

This project delivers a data-driven forecasting pipeline that takes historical ESG data and produces actionable emissions projections, broken down by emissions scope, time period, and asset type.

---

## Business Problem

Nexygen's emissions data was fragmented across procurement systems, metering platforms, and operational records. The company had no reliable way to predict whether its decarbonization efforts were keeping pace with its stated climate targets. This created compounding challenges:

- **Compliance gaps:** Climate disclosure frameworks in the UK and EU are increasingly requiring companies to submit forward-looking emissions estimates, not just year-end totals.
- **Operational blind spots:** Variables such as shifts in energy demand, evolving fuel procurement choices, and infrastructure rollouts all have emissions consequences that weren't being modeled.
- **Investor confidence:** ESG-aligned shareholders expect quantified, defensible projections — not just narrative commitments — before they will endorse a company's sustainability roadmap.
- **Reporting inefficiency:** ESG reporting was largely manual, time-intensive, and inconsistent, making it difficult to turn emissions data into executive-ready insights.

Without a structured forecasting capability, the company risked falling behind on regulatory expectations, losing credibility with sustainability-focused capital, and making uninformed decisions about infrastructure and energy procurement.

---

## What Are Scope 1 & 2 Emissions?

**Scope 1** covers greenhouse gases released directly from a company's own operations — fuel burned by company vehicles, on-site combustion equipment, and other controlled sources.

**Scope 2** covers the indirect emissions tied to purchased energy (electricity, heat, or steam) that is generated off-site but consumed in the company's facilities.

Together, these two categories form the foundation of a company's operational carbon footprint and are the primary metrics used in climate performance reporting.

---

## Why This Project Matters

This forecasting initiative was driven by five interconnected priorities:

1. **Keeping commitments honest** — Projections grounded in data allow the company to verify whether current decarbonization initiatives are sufficient, or whether corrective action is needed.
2. **Staying ahead of regulators** — Producing credible forward-looking emissions data aligns with tightening disclosure standards across UK and international climate frameworks.
3. **Informing operational decisions** — Scenario-aware forecasts let leadership evaluate the carbon trade-offs of choices like switching fuel sources, deploying efficiency upgrades, or absorbing demand growth.
4. **Building external trust** — Transparent, evidence-based projections strengthen relationships with investors focused on ESG performance and customers who prioritize sustainability.
5. **Managing financial exposure** — Anticipating emissions trajectories enables proactive planning for carbon pricing fluctuations, energy costs, and capital expenditure timing.

---

## Dataset

**File:** `data/ESG_Data.csv`

The dataset contains daily ESG records with the following key fields:

| Column                   | Description                                            |
| ------------------------ | ------------------------------------------------------ |
| `Date`                   | Observation date (used as the time index)              |
| `Asset_ID`               | Identifier for the emitting asset or facility          |
| `Energy_Type`            | Category of energy consumed                            |
| `Emission_Type`          | Scope classification (`Scope 1` or `Scope 2`)          |
| `Emissions_tCO2e`        | Emissions volume in tonnes of CO₂ equivalent           |
| `Target_Emissions_tCO2e` | Annual emissions target set for the corresponding year |
| `Year`                   | Calendar year extracted from the date                  |

---

## Project Structure

```
nexygen-emissions-forecasting/
│
├── data/
│   └── ESG_Data.csv               # Raw ESG emissions dataset
│
├── preprocess.ipynb               # Main notebook: EDA, preprocessing, and modeling
│
├── README.md                      # Project documentation
```

---

## Methodology

The notebook follows a structured analytics workflow:

### 1. Data Examination

- Shape, schema, and date range inspection
- Duplicate detection (both row-level and key-level: `Date`, `Asset_ID`, `Energy_Type`)
- Cardinality checks on categorical columns
- Distribution analysis (histograms and boxplots) across all numerical features

### 2. Exploratory Data Analysis

- Aggregated emissions by scope type
- Time-series trends visualized at daily, monthly, and yearly granularity
- Actual emissions benchmarked against annual reduction targets
- Seasonal patterns analyzed by calendar month to detect cyclical behavior

### 3. Temporal Train/Test Split

Data is split at the 80th percentile of the date range to preserve chronological order — a critical requirement for time-series evaluation.

### 4. Modeling

Separate models are trained for Scope 1 and Scope 2, given that they represent structurally different emissions processes.

### 5. Evaluation

Model outputs are compared against held-out test data using standard regression metrics.

---

## Models Used

### Scope 1 — SARIMAX (Seasonal ARIMA with Exogenous Variables)

Scope 1 emissions often exhibit seasonal patterns tied to operational cycles, making SARIMAX a suitable choice.

| Model Version | Configuration                                    |
| ------------- | ------------------------------------------------ |
| Baseline      | `seasonal_order=(0, 0, 0, 365)`                  |
| Improved      | `order=(1, 1, 1)`, `seasonal_order=(3, 0, 2, 7)` |

### Scope 2 — ARIMA (AutoRegressive Integrated Moving Average)

Scope 2 emissions, shaped by purchased electricity patterns, are modeled with ARIMA.

| Model Version | Configuration                      |
| ------------- | ---------------------------------- |
| Baseline      | Default ARIMA (no specified order) |
| Improved      | `order=(5, 1, 4)`                  |

---

## Evaluation Metrics

Each model is assessed using three standard metrics:

| Metric       | Description                                                          |
| ------------ | -------------------------------------------------------------------- |
| **R² Score** | Proportion of variance explained by the model (higher is better)     |
| **MAE**      | Mean Absolute Error — average magnitude of prediction error in tCO₂e |
| **MSE**      | Mean Squared Error — penalizes larger deviations more heavily        |

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-org/nexygen-emissions-forecasting.git
cd nexygen-emissions-forecasting
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add the dataset

Place `ESG_Data.csv` in the `data/` directory.

### 4. Run the notebook

```bash
jupyter notebook preprocess.ipynb
```

---

## Dependencies

```txt
pandas
numpy
matplotlib
statsmodels
scikit-learn
warnings
jupyter
```

---

_This project was developed as part of Nexygen Energy's internal sustainability analytics initiative. All data is proprietary and for internal use only._
