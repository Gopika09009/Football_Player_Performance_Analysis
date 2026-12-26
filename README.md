python data-analytics football-analytics flask pandas numpy plotly javascript full-stack data-visualization sports-analytics eda

# ⚽ FootMetrics – Football Player Performance Analysis

### Beyond the Scoreboard | Turning Football Data into Actionable Insights

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

---

## 📌 Project Overview

FootMetrics – Football Player Performance Analysis is an end-to-end data analytics and full-stack web development project designed to analyse football player statistics, scoring efficiency, league performance, seasonal trends, and advanced performance metrics using real-world football data.

The project processes 34,815 football player performance records across six major football leagues and 11 seasons. It transforms raw statistical data into meaningful insights through Python-based data preprocessing, exploratory data analysis, statistical analysis, professional visualizations, and an interactive web application.

FootMetrics provides a centralized platform for exploring historical football statistics, comparing players, identifying performance trends, and understanding the relationship between actual goals and expected goals.

---

## 🎯 Project Objectives

- Analyse football player performance across multiple seasons.
- Identify leading goal scorers and assist providers.
- Evaluate scoring efficiency and attacking contributions.
- Compare individual football players using advanced statistical metrics.
- Analyse league-wise and season-wise performance trends.
- Understand the relationship between actual goals and expected goals.
- Examine player performance across different playing positions.
- Develop an interactive football analytics website.
- Transform complex football statistics into accessible, meaningful insights.

---

## 📂 Dataset Information

The dataset is based on historical football player statistics aggregated from Understat.

| Dataset Attribute | Description |
|---|---|
| Dataset Name | Football Player Performance Dataset |
| Total Records | 34,815 |
| Total Columns | 23 |
| Unique Player IDs | 10,541 |
| Football Leagues | 6 |
| Seasons | 11 |
| Starting Season | 2014/15 |
| Ending Season | 2024/25 |
| Dataset Format | CSV |
| Data Source | Understat |
| Analysis Tool | Python |
| Development Environment | Visual Studio Code |

### Football Leagues Covered

- English Premier League
- Spanish La Liga
- German Bundesliga
- Italian Serie A
- French Ligue 1
- Russian Premier League

### Dataset Attributes

| Column | Description |
|---|---|
| id | Unique player identifier |
| player_name | Football player name |
| team_title | Associated football club |
| league | Football league |
| season | Football season |
| year | Season starting year |
| games | Number of appearances |
| time | Total minutes played |
| goals | Actual goals scored |
| assists | Total assists provided |
| shots | Total shots attempted |
| key_passes | Passes leading to shots |
| position | Recorded playing positions |
| primary_position | Primary position category |
| xg | Expected goals |
| xa | Expected assists |
| npg | Non-penalty goals |
| npxg | Non-penalty expected goals |
| xgbuildup | Expected goals buildup contribution |
| xgchain | Expected goals chain contribution |
| yellow_cards | Yellow cards received |
| red_cards | Red cards received |
| scrape_timestamp | Data collection timestamp |

---

## 🛠️ Tools and Technologies

### Data Analytics

- Python – Data processing and statistical analysis.
- Pandas – Data manipulation, aggregation and preprocessing.
- NumPy – Numerical calculations and statistical operations.
- Matplotlib – Analytical visualizations.
- Seaborn – Statistical data visualizations.
- Jupyter Notebook – Interactive analysis and documentation.
- OpenPyXL – Excel report generation.

### Full-Stack Web Development

- Flask – Python backend framework.
- HTML5 – Website structure.
- CSS3 – Responsive styling and visual design.
- JavaScript – Dynamic website functionality.
- Plotly.js – Interactive charts and visualizations.
- REST API – Communication between frontend and backend.

### Development and Version Control

- Visual Studio Code
- Git
- GitHub

---

## 🔄 Project Workflow

Raw Football Dataset → Data Exploration → Data Cleaning → Data Validation → Statistical Analysis → Data Visualization → Performance Insights → Full-Stack Website → Project Documentation

### Data Cleaning and Preprocessing

The dataset was inspected and validated to ensure consistency and reliability before performing statistical analysis.

The preprocessing activities included:

- Inspecting dataset dimensions and column names.
- Identifying missing and duplicate records.
- Standardizing column names.
- Removing unnecessary whitespace.
- Validating numerical and categorical data.
- Converting columns into appropriate data types.
- Checking for negative performance values.
- Validating goals and non-penalty goals.
- Preserving the original dataset.
- Exporting the cleaned dataset in CSV and Excel formats.

### Data Quality Summary

| Quality Metric | Result |
|---|---:|
| Total Records | 34,815 |
| Missing Values | 0 |
| Exact Duplicate Records | 0 |
| Negative Numerical Values | 0 |
| Columns | 23 |

The source dataset was already largely structured and clean. The preprocessing stage focused on validation and standardization rather than unnecessarily altering original football statistics.

---

## 📊 Exploratory Data Analysis and Visualizations

### 01. Top 10 Goal Scorers

Identifies the highest-scoring football players across the available leagues and seasons, highlighting consistent attacking contributions.

![Top Goal Scorers](charts/top_10_goal_scorers.png)

### 02. Top 10 Assist Providers

Analyses creative performance by identifying players who contributed the highest number of assists.

![Top Assist Providers](charts/top_10_assist_providers.png)

### 03. League-wise Goal Analysis

Compares cumulative goal production across the six football leagues.

![League Analysis](charts/league_wise_goal_analysis.png)

### 04. Season-wise Goal Trends

Examines historical changes in goal production across 11 football seasons.

![Seasonal Trends](charts/season_wise_goal_trends.png)

### 05. Actual Goals vs Expected Goals

Evaluates the relationship between actual scoring performance and expected goals using a scatter plot and statistical correlation.

![Expected Goals Analysis](charts/goals_vs_expected_goals.png)

### 06. Position-wise Player Performance

Compares average scoring contributions across different primary player positions.

![Position Analysis](charts/position_wise_player_analysis.png)

### 07. Playing Time Distribution

Examines the distribution of playing minutes across player records using a histogram.

![Playing Time Distribution](charts/playing_time_distribution.png)

---

## 📈 Key Performance Indicators

| Performance Indicator | Value |
|---|---:|
| Total Player Records | 34,815 |
| Unique Player IDs | 10,541 |
| Total Goals | 59,714 |
| Total Assists | 41,736 |
| Football Leagues | 6 |
| Football Seasons | 11 |
| Average Playing Time per Record | 1,274.97 minutes |
| Median Playing Time per Record | 1,164 minutes |
| Goals and xG Correlation | 0.938 |

---

## 🏆 Key Findings and Insights

### Leading Goal Scorers

| Rank | Player | Total Goals |
|---:|---|---:|
| 1 | Robert Lewandowski | 307 |
| 2 | Harry Kane | 272 |
| 3 | Lionel Messi | 253 |
| 4 | Cristiano Ronaldo | 234 |
| 5 | Kylian Mbappé | 223 |

Robert Lewandowski recorded the highest cumulative goals within the dataset's available leagues and seasons.

### Leading Assist Providers

| Player | Total Assists |
|---|---:|
| Kevin De Bruyne | 138 |
| Thomas Müller | 126 |
| Lionel Messi | 126 |
| Mohamed Salah | 106 |
| Ángel Di María | 86 |

Kevin De Bruyne emerged as the leading assist provider, demonstrating outstanding creative contributions within the dataset.

### League Performance

| Football League | Total Goals |
|---|---:|
| English Premier League | 11,326 |
| Serie A | 11,159 |
| La Liga | 10,679 |
| Ligue 1 | 10,197 |
| Bundesliga | 9,924 |
| Russian Premier League | 6,429 |

The English Premier League recorded the highest cumulative goal count among the available leagues. Differences in league size, season coverage and player records should be considered when comparing these totals.

### Seasonal Performance

The 2022/23 football season recorded the highest cumulative goal count, with 5,596 goals across the leagues represented in the dataset.

### Expected Goals Analysis

The correlation between actual goals and expected goals was approximately 0.938, indicating a strong positive relationship between expected scoring opportunities and actual scoring performance.

### Position-wise Performance

Forwards recorded an average of approximately 4.68 goals per player record, representing the highest average scoring contribution among the recorded primary position categories.

---

## 🧮 Advanced Football Performance Metrics

FootMetrics includes advanced statistical metrics to evaluate attacking performance and scoring efficiency.

| Metric | Calculation |
|---|---|
| Goal Contributions | Goals + Assists |
| Goals per 90 Minutes | Goals ÷ Minutes × 90 |
| Assists per 90 Minutes | Assists ÷ Minutes × 90 |
| Shot Conversion Rate | Goals ÷ Shots × 100 |
| Goals per Match | Goals ÷ Appearances |
| xG Difference | Actual Goals − Expected Goals |
| xA Difference | Actual Assists − Expected Assists |

Rate-based calculations account for zero denominators to avoid invalid numerical results.

---

## 🌐 FootMetrics – Full-Stack Web Application

The project includes a professional football analytics website that transforms the historical dataset into an interactive digital analytics platform.

The website combines a Python-powered backend with a responsive frontend to provide dynamic statistics, interactive visualizations, player comparisons, advanced analytics and dataset exploration.

### Website Design

The application features a premium sports analytics theme with:

- Midnight navy and electric green colour combinations.
- Professional football-themed interface.
- Responsive dashboard layouts.
- Interactive KPI cards.
- Sidebar navigation.
- Smooth transitions and animations.
- Light and dark mode.
- Interactive charts and statistical tables.

### Website Modules

| Module | Functionality |
|---|---|
| Executive Dashboard | Overall football statistics and KPIs |
| Player Performance | Player rankings and statistical analysis |
| Player Comparison | Side-by-side comparison of football players |
| League Analysis | Comparison of football leagues |
| Seasonal Trends | Historical performance visualization |
| Advanced Analytics | Expected goals and statistical analysis |
| Dataset Explorer | Search, filter and export football data |
| About Project | Project methodology and dataset information |

### Interactive Features

- Dynamic player selection.
- League and season filters.
- Club and position filters.
- Interactive statistical charts.
- Searchable dataset tables.
- CSV upload and download functionality.
- Player performance comparison.
- Automated analytical calculations.
- Responsive user interface.

The website uses actual dataset values rather than randomly generated or hardcoded football statistics.

---

## 📁 Project Structure

```text
Football_Player_Performance_Analysis/
│
├── football_analysis.ipynb
├── football_real_raw_dataset.csv
├── README.md
│
├── charts/
│   ├── top_10_goal_scorers.png
│   ├── top_10_assist_providers.png
│   ├── league_wise_goal_analysis.png
│   ├── season_wise_goal_trends.png
│   ├── goals_vs_expected_goals.png
│   ├── position_wise_player_analysis.png
│   └── playing_time_distribution.png
│
├── data/
│   ├── football_player_performance_cleaned.csv
│   ├── football_player_performance_cleaned.xlsx
│   │
│   └── analysis_results/
│       ├── player_performance_summary.csv
│       ├── league_performance_summary.csv
│       ├── season_performance_summary.csv
│       ├── top_10_goal_scorers.csv
│       ├── top_10_assist_providers.csv
│       └── Football_Player_Analysis_Report.xlsx
│
└── FootMetrics/
    ├── app.py
    ├── analytics.py
    ├── requirements.txt
    ├── README.md
    ├── test_analytics.py
    │
    ├── data/
    │   └── football_real_raw_dataset.csv
    │
    ├── templates/
    │   └── index.html
    │
    └── static/
        ├── css/
        │   └── style.css
        └── js/
            └── app.js
```

---

## 🚀 Installation and Execution

### Prerequisites

Ensure the following software is installed:

- Python
- Visual Studio Code
- Git
- A modern web browser

### Step 1 – Download the Repository

Download or clone the repository from GitHub and open the project folder in Visual Studio Code.

### Step 2 – Navigate to the Website Directory

```bash
cd FootMetrics
```

### Step 3 – Install Required Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4 – Run the Flask Application

```bash
python app.py
```

### Step 5 – Open the Website

Open the following address in your web browser:

http://127.0.0.1:5000

## 📊 Project Presentation

A professional project presentation covering data cleaning,
exploratory data analysis, player performance metrics,
visualizations, key insights and conclusions.

[📥 Download Project Presentation (PPT)](./Football%20Player%20Performance%20Analysis.pptx)

### Running the Python Analysis

Install the required analytics libraries:

```bash
pip install pandas numpy matplotlib seaborn openpyxl jupyter
```

Open `football_analysis.ipynb` in Visual Studio Code, select the Python kernel, and execute the notebook cells sequentially to reproduce the analysis and visualizations.

---

## 📑 Final Project Deliverables

- Original football dataset.
- Validated and cleaned CSV dataset.
- Cleaned Excel dataset.
- Python Jupyter Notebook.
- Seven high-resolution analytical charts.
- Player performance summary.
- League performance summary.
- Season-wise performance summary.
- Comprehensive Excel analytical report.
- Interactive full-stack website.
- Python backend source code.
- Frontend source code.
- GitHub project documentation.

---

## 💼 Business Applications

Football performance analytics can support various sports-related analytical applications, including:

- Player scouting and recruitment.
- Football performance evaluation.
- Historical player comparison.
- Sports journalism and statistical reporting.
- League performance benchmarking.
- Team performance research.
- Player contribution analysis.
- Data-driven football research.

---

## ⚠️ Project Limitations

- The dataset covers selected football leagues and seasons rather than every professional football competition.
- Player rankings reflect statistics available within the dataset and do not represent complete career totals.
- Cumulative league goals are influenced by competition size and dataset coverage.
- Expected goals are statistical estimates rather than guaranteed scoring outcomes.
- Historical performance does not guarantee future performance.
- The website is designed for historical analysis rather than live football score tracking.

---

## 🔮 Future Enhancements

- Machine learning-based player performance prediction.
- Player clustering and statistical segmentation.
- Football talent identification models.
- Advanced team comparison dashboards.
- Interactive football pitch visualizations.
- Player transfer and market value analysis.
- Live football data integration through authorized APIs.
- Cloud-based website deployment.
- Additional football league and competition coverage.

---

## 📚 Skills Demonstrated

- Python Programming
- Data Cleaning and Preprocessing
- Exploratory Data Analysis
- Statistical Analysis
- Data Validation
- Feature Engineering
- Data Aggregation
- Data Visualization
- KPI Development
- Business Intelligence
- Dashboard Development
- Full-Stack Web Development
- Flask Application Development
- Interactive Data Analytics
- Technical Documentation
- GitHub Portfolio Management

---

## 🏁 Conclusion

FootMetrics demonstrates the practical application of Python, statistical analysis, data visualization, and full-stack web development in the sports analytics domain.

By analysing 34,815 football performance records
