# 🏀 NBA Statistics Data Ingestion & Analysis Pipeline

## Overview
This project implements a Python-based data ingestion, processing, analysis, and reporting pipeline for NBA basketball statistics.  
It simulates real-world workflows used in sports analytics and fan-facing data products by transforming raw player statistics into meaningful insights and visual reports.

The pipeline is designed to be simple, reproducible, and extensible, making it suitable for analytics, reporting, and future machine learning applications.

---

## Objectives
- Ingest raw NBA player statistics data
- Perform data cleaning and preprocessing
- Analyze player performance metrics
- Generate automated analytical reports
- Create visualizations to highlight insights

---

## Project Structure
nba/
├── data/
│ └── raw/
│ └── database_24_25.csv
├── reports/
│ ├── top_10_scorers.csv
│ └── top_10_scorers.png
├── main.py
├── requirements.txt
└── README.md


---

## Tech Stack
- Programming Language: Python  
- Libraries: Pandas, Matplotlib  
- Version Control: Git & GitHub  

---

## Data Pipeline Workflow
1. Data Ingestion  
   Loads raw NBA player statistics from CSV files.

2. Data Cleaning & Processing  
   Filters relevant columns, handles missing values, and prepares data for analysis.

3. Data Analysis  
   Identifies top-performing players based on scoring metrics.

4. Reporting & Visualization  
   Automatically generates CSV reports and graphical visualizations.

---

## Output Examples
- Top 10 Scorers Report (CSV format)
- Bar chart visualization highlighting scoring leaders

These outputs demonstrate how basketball statistics can be converted into fan-facing analytical content.

---

## How to Run the Project
1. Install required dependencies:
2. Run the pipeline:


After execution, all reports and visualizations are generated in the `reports/` directory.

---

## Use Case & Relevance
This project reflects real-world responsibilities in sports data engineering and analytics, including:
- Maintaining structured historical records
- Supporting content and analytics teams with data-driven insights
- Building foundations for scalable and production-ready data systems

---

## Future Enhancements
- Integration with SQL databases
- REST APIs for serving analytics
- Advanced analytics and machine learning models
- Real-time data ingestion and dashboards

---

## Author
Snehal Mohite  
M.Tech Computer Engineering, VJTI Mumbai
