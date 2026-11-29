# Sales Data Analysis

A data analysis project I built to practise the full workflow on one dataset - cleaning messy data,
answering business questions with Pandas, making charts, and then writing the same analysis in SQL.

Honestly, the cleaning part taught me more than the charts. Real data is never clean, and this dataset
deliberately has duplicates, missing quantities and two different date formats, like the files I have
seen in internships and college work.

## What it does
- Generates a realistic sales dataset for an Indian store chain (5,000 orders, year 2024, 8 cities)
- Cleans it: removes duplicates, fixes dates, fills missing values
- Adds a revenue column (quantity x price after discount)
- Answers: total revenue, best category, top products, best city, monthly trend, payment mode share
- Saves 4 charts in `output/`
- `sql_queries.sql` has the same questions written in SQL, including a WHERE vs HAVING example

## Tech used
Python, Pandas, NumPy, Matplotlib, Seaborn, SQL

## How to run
```bash
pip install -r requirements.txt
python generate_data.py
python analysis.py
```
Charts will appear in the `output/` folder and the cleaned file in `data/sales_data_clean.csv`.

## Key findings
- Electronics brings the highest revenue even though Groceries gets more small orders - ticket size matters.
- UPI is the most used payment mode, which matches what we see in real life now.
- Revenue stays fairly steady month to month with small festival-season bumps.
- A few products (Jackets, Bluetooth Speakers, Jeans) earn a lot from very few orders - worth promoting more.

## What I would do next
Make a Power BI dashboard from the cleaned CSV so the same insights are interactive instead of static charts.

---
Owais Rashid Bhat - BCA (AI & ML), Lovely Professional University
