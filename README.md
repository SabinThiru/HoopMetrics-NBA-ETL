# HoopMetrics ETL

HoopMetrics ETL is a Python and MySQL data engineering project that extracts NBA player statistics from Basketball-Reference, cleans selected performance metrics, loads the data into a MySQL database, and supports SQL-based analysis of player efficiency and season-over-season trends.

## Project Overview

This project follows a basic ETL workflow:

1. Extract player statistics from Basketball-Reference
2. Save raw CSV files locally
3. Clean and reduce the dataset using Pandas
4. Load cleaned data into MySQL
5. Run SQL queries to analyze player performance

The goal of the project is to answer questions such as:

- Who were the top scorers by season?
- Which high-volume scorers were the most efficient?
- Which players had the strongest advanced metrics?
- Which players improved the most season-over-season?
- Which players had high usage but lower scoring efficiency?

## Tech Stack

- Python
- Pandas
- Requests
- SQLAlchemy
- PyMySQL
- MySQL
- DataGrip
- PyCharm
- Basketball-Reference

## Project Structure

```text
nba-player-efficiency-etl/
│
├── data/
│   ├── raw/
│   └── clean/
│
├── sql/
│   ├── create_tables.sql
│   └── analysis_queries.sql
│
├── src/
│   ├── extract.py
│   ├── clean.py
│   └── load.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md