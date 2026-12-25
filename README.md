# 🦉 Owl-conomics | Zippto Night Owl

### Data-Driven Evaluation of Late-Night Grocery Delivery

**India AI Open — Round 2 | Data Analyst (Gen AI)**

[🌐 Live Dashboard](https://owl-conomics.streamlit.app/) | [📄 Final Analysis Report](Owl-conomics_Report.pdf)

## 📌 Project Overview

Owl-conomics evaluates the financial sustainability, customer behaviour and operational performance of Zippto's midnight-to-4 AM grocery delivery service across four Indian cities.

The project combines exploratory data analysis, unit economics, statistical hypothesis testing, demand forecasting and interactive visualization to answer a central business question:

**Should Zippto continue, restructure or discontinue its nighttime delivery operations?**

## 🎯 Objectives

- Clean and validate approximately 340,000 raw order records.
- Calculate contribution margins and city-level break-even requirements.
- Answer 12 business questions using data-driven analysis.
- Evaluate the effectiveness of a randomized free-delivery experiment.
- Develop an interactive executive dashboard.
- Investigate daytime demand spillover.
- Forecast nighttime order demand.
- Provide an evidence-based recommendation to the CFO.

## 📊 Key Findings

| Metric | Result |
|---|---:|
| Cleaned delivered orders | 316,981 |
| Post-launch orders | 173,726 |
| Nighttime orders | 29,343 |
| Nighttime order share | 16.89% |
| Daytime margin per order | ₹94.88 |
| Nighttime margin per order | −₹24.36 |
| Total nighttime contribution loss | ₹7.15 lakh |
| Nighttime repeat purchase rate | 85.72% |
| Free-delivery frequency lift | 14.86% |

Free delivery significantly increased order frequency but negatively affected contribution margins per assigned customer. Its promotional effect also declined over time.

## 🧠 Business Recommendation

**Restructure Night Owl rather than discontinue it entirely.**

- **Bengaluru:** Continue operations with profitability improvements.
- **Mumbai:** Optimize costs and monitor break-even progress.
- **Gurugram and Hyderabad:** Pilot reduced store coverage or operating hours.
- Replace blanket free delivery with targeted incentives and controlled experiments.

## 🖥️ Interactive Dashboard

**[Explore Owl-conomics](https://owl-conomics.streamlit.app/)**

The Streamlit dashboard includes:

- Six key performance indicators.
- Interactive city, hour-band, week and experiment-group filters.
- Weekly order trends.
- City-level profitability analysis.
- Day versus night comparisons.
- Experiment-group performance.
- Store-level drilldown.
- Filtered CSV export.

The dashboard features a custom moonlight-inspired executive theme.

## 📄 Final Analysis Report

**[Read the complete business analytics report](Owl-conomics_Report.pdf)**

The report covers data quality, unit economics, all 12 business questions, randomized experiment analysis, a CFO decision memo, bonus analyses and methodological limitations.

## 🔬 Bonus Analyses

### 1. Daytime Spillover

Investigated whether nighttime delivery adoption and free-delivery assignment influenced daytime ordering behaviour.

- Observational comparison: p = 0.960.
- Randomized treatment-control comparison: p = 0.275.

No statistically significant evidence of daytime spillover was detected.

### 2. Four-Week Demand Forecasting

Compared three forecasting models using a chronological train-test split.

| Model | Test MAE |
|---|---:|
| Three-week Moving Average | 25.83 |
| Naive Baseline | 84.50 |
| Linear Regression | 127.31 |

The three-week moving average achieved the lowest holdout error.

**Forecast:** Approximately 3,581 nighttime orders per week for the four weeks following the observed dataset.

## 🛠️ Technology Stack

- Python
- Pandas and NumPy
- SciPy
- Scikit-learn
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook
- Git and GitHub

## 📁 Repository Structure

```text
zippto-night-owl/
├── .streamlit/
│   └── config.toml
├── .gitignore
├── app.py
├── zippto_data.ipynb
├── dashboard_data.csv
├── Owl-conomics_Report.pdf
├── owl.svg
├── requirements.txt
└── README.md
```

The raw competition datasets are excluded from the public repository. The dashboard uses processed data with recoded customer and order identifiers.

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/ece25209-a11y/zippto-night-owl.git
cd zippto-night-owl
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Launch the dashboard

```bash
python -m streamlit run app.py
```

### 4. Reproduce the complete analysis

Obtain the original competition datasets and place the required files in the project directory:

- orders.csv
- customers.csv
- stores.csv
- riders.csv
- experiment_assignment.csv
- cost_rider_by_hour.csv
- cost_sheet.json

Open `zippto_data.ipynb` and execute the cells sequentially.

## 📈 Statistical Methodology

- Randomization balance checks
- Welch's independent two-sample t-test
- Two-proportion Z-test
- 95% confidence intervals
- Intention-to-treat customer-level analysis
- Promotional effect decay analysis
- Break-even analysis
- Chronological train-test splitting
- Forecast evaluation using Mean Absolute Error (MAE)

## ⚠️ Limitations

- Allocated fixed store costs may not represent immediately avoidable expenses.
- Break-even estimates assume unchanged average revenue and cost structures.
- Repeat purchase rates depend on the selected observation period.
- Observational comparisons do not establish causality.
- Forecasting is based on eight weekly observations and a two-week holdout, limiting generalizability.
- Proposed operational changes require further controlled testing.

## 🤖 AI Usage

Generative AI assisted with analytical planning, implementation, debugging, visualization and documentation.

Suggestions were evaluated through data validation, statistical calculations, reconciliation checks and independent business judgment.

A key correction involved distinguishing allocated fixed costs from genuinely avoidable operational expenses, preventing overestimation of potential restructuring savings.

## 📚 Dataset

The dataset was provided as part of the India AI Open Round 2 competition.

Original datasets can be obtained through the official competition portal. Raw datasets are excluded from this repository, while processed data is included to support dashboard functionality.

## 🏁 Conclusion

Customer demand alone does not guarantee sustainable profitability.

Owl-conomics demonstrates how statistical evidence, unit economics and operational intelligence can transform raw transactional data into actionable business decisions.

The recommended strategy is selective restructuring, disciplined experimentation and continuous profitability monitoring.

---

**Built for India AI Open 2026 — Round 2**

*Turning midnight orders into meaningful business insights.*