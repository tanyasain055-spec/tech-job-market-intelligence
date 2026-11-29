
# Tech Job Market Intelligence

**INDIA · TECHNOLOGY · DATA INTELLIGENCE**

An interactive dashboard exploring technology skill demand, disclosed salary trends, and market positioning in India's tech industry.

## 📌 Project Overview

This project analyzes technology skills using job-market and salary datasets to identify:

- Which technology skills have the highest job demand.
- How disclosed median salaries vary across skills.
- Which skills perform well in both demand and salary.
- How different skills compare through relative market scores.

The dashboard is built using Python and Streamlit.

## 🚀 Features

- **Market Overview:** Total skills tracked, job-skill associations, and salary records.
- **Skill Demand Analysis:** Top 10 most demanded technology skills.
- **Salary Analysis:** Median disclosed salary comparison.
- **Skill Intelligence Ranking:** Relative demand, salary, and intelligence scores.
- **Skill Explorer:** Interactive skill selection with individual metrics.
- **Demand vs Salary Analysis:** Visual comparison of skill positioning.
- **Quadrant Analysis:** Four-category market classification.
- **Data Quality Checks:** Missing values, duplicate records, and salary coverage.
- **Colab Analysis Report:** View and download detailed analysis results.

## 🛠️ Technologies Used

- Python
- Pandas
- Matplotlib
- Streamlit
- Google Colab

## 📊 Dataset Information

**Source:** Jobspiq India

**Snapshot date:** 18 October 2026

| Dataset | Records |
|---|---:|
| Skills Demand | 76 |
| Salary Records | 25 |
| Matched Skills | 15 |
| Unmatched Skills | 61 |

Salary analysis is limited to skills with matching disclosed salary records.

## 🧠 Analytical Methodology

### 1. Demand Score
Skills are ranked by active job counts and converted into percentile scores from 0 to 100.

### 2. Salary Score
Skills are ranked by median disclosed salary and converted into percentile scores from 0 to 100.

### 3. Intelligence Score

Intelligence Score = (Demand Score + Salary Score) / 2

Both dimensions receive equal weight.

### 4. Skill Classification

Skills are classified into four categories using a score threshold of 50 for demand and salary.

## ⚠️ Limitations

- The dataset is a snapshot, not live market data.
- Salary figures represent disclosed salary information only.
- Salary sample sizes vary across skills.
- Salary coverage is limited to 15 matched skills.
- Scores are relative rankings, not predictions of future salaries or employment opportunities.
- Job counts across different skills may overlap.

## 💻 Run Locally

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project folder:

```bash
cd job-market-intelligent
```

Install dependencies:

```bash
pip install streamlit pandas matplotlib
```

Run the application:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## 📁 Project Structure

```text
job-market-intelligent/
│
├── app.py
├── skills-demand-india.csv
├── tech-salaries-stated-india.csv
├── skill_intelligence_report.csv
├── README.md
└── .streamlit/
    └── config.toml
```

## 🎯 Project Objective

To transform raw job-market data into interactive insights that help explore technology skill demand, salary trends, and relative market positioning in India's technology sector.