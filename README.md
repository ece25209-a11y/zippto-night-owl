# 🦉 Zippto Night Owl

### Data-Driven Evaluation of Late-Night Grocery Delivery

**India AI Open — Round 2 | Data Analyst (Gen AI)**

## 📌 Project Overview

Zippto Night Owl evaluates the financial sustainability, customer behaviour and operational performance of a midnight-to-4 AM grocery delivery service across four Indian cities.

The project combines exploratory data analysis, unit economics, statistical hypothesis testing and interactive visualization to answer a central business question:

**Should Zippto continue, restructure or discontinue its nighttime delivery operations?**

## 🎯 Objectives

- Clean and validate approximately 340,000 raw order records.
- Calculate contribution margins and city-level break-even requirements.
- Answer 12 business questions using data-driven analysis.
- Evaluate the effectiveness of a randomized free-delivery experiment.
- Develop an interactive executive dashboard.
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

Free delivery significantly increased order frequency but negatively affected customer-level contribution margins. Its promotional effect also declined over time.

## 🧠 Business Recommendation

**Restructure Night Owl rather than discontinue it entirely.**

- Bengaluru: Continue operations with profitability improvements.
- Mumbai: Optimize costs and monitor break-even progress.
- Gurugram and Hyderabad: Pilot reduced store coverage or operating hours.
- Replace blanket free delivery with targeted incentives.

## 🖥️ Interactive Dashboard

The Streamlit dashboard includes:

- Six key performance indicators.
- Interactive city, hour-band, week and experiment-group filters.
- Weekly order trends.
- City-level profitability analysis.
- Day versus night comparisons.
- Experiment-group performance.
- Store-level drilldown.
- Filtered CSV export.

The dashboard uses a custom moonlight-inspired executive theme.

**Live dashboard:** Deployment pending.

## 🛠️ Technology Stack

- Python
- Pandas and NumPy
- SciPy
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook

## 📁 Project Structure

```text
zippto_night_owl_v1/
├── .streamlit/
│   └── config.toml
├── .gitignore
├── app.py
├── zippto_data.ipynb
├── dashboard_data.csv
├── orders.csv
├── customers.csv
├── stores.csv
├── riders.csv
├── experiment_assignment.csv
├── cost_rider_by_hour.csv
├── cost_sheet.json
├── owl.svg
├── requirements.txt
└── README.md
```

## 🚀 Run Locally

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
python -m streamlit run app.py
```

For the complete analytical workflow, open `zippto_data.ipynb` and execute the cells sequentially with the required datasets available in the project directory.

## 📈 Statistical Methodology

- Randomization balance checks
- Welch's independent two-sample t-test
- Two-proportion Z-test
- 95% confidence intervals
- Customer-level experiment analysis
- Promotional effect decay analysis
- Break-even analysis

## ⚠️ Limitations

- Allocated fixed store costs may not represent immediately avoidable expenses.
- Break-even estimates assume unchanged average revenue and cost structures.
- Repeat purchase rates depend on the selected observation period.
- Proposed operational changes require further controlled testing.

## 🤖 AI Usage

Generative AI assisted with analytical planning, implementation, debugging, visualization and documentation. Suggestions were evaluated using data validation, statistical calculations and independent business judgment.

## 📚 Dataset

Provided as part of the India AI Open Round 2 competition.

## 🏁 Conclusion

Customer demand alone does not guarantee sustainable profitability. Zippto Night Owl demonstrates the importance of combining statistical evidence, unit economics and operational decision-making to achieve