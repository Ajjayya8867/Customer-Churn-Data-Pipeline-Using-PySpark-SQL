# Customer Churn Data Pipeline

## Project
An analytics engineering pipeline that prepares customer, subscription and usage data for churn analysis.

## Architecture
CSV/API sources -> PySpark cleaning -> Customer feature table -> SQL analytics

## Technologies
- Python
- PySpark
- SQL
- MySQL-ready analytics layer
- Power BI-ready output

## Pipeline
1. Ingest customer, subscription and usage data.
2. Clean nulls and duplicate records.
3. Join customer and usage information.
4. Create customer-level features:
   - total usage
   - support tickets
   - monthly spend
   - tenure
   - churn flag
5. Produce an analytics-ready customer feature table.

## Business questions
- Which customer segments have the highest churn?
- Does low usage correlate with churn?
- Which customers have high spend but are at risk?
- What is the churn rate by plan?
