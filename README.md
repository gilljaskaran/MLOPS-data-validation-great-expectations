# MAI201 Assignment 2

## Student Information
**Name:** Jaskaran Singh

## Project Overview
This project applies the concepts of automated data validation and unit
testing using Great Expectations and Pytest. The customer dataset, which
contains several intentional data quality problems, has been tested
against a set of predefined expectations to detect and quantify those
issues.

## Project Files
- `setup_ge.py` – Builds the Great Expectations datasource and expectation suite
- `run_validation.py` – Runs the validation checkpoint and builds Data Docs
- `assignment2_report.md` – Assignment report
- `data/customer_data.csv` – Dataset
- `data_utils.py` – Data cleaning utility functions
- `tests/test_data_utils.py` – Pytest test cases
- `gx/` – Great Expectations project (expectation suite, checkpoint, Data Docs)

## Technologies Used
- Python
- Pandas
- Great Expectations
- Pytest

## Validation Summary
Eight data validation expectations were created:

1. Customer ID should not be null
2. Customer ID should be unique
3. Age should be between 0 and 120
4. Email should match a valid format
5. Salary should have at least 95% non-null values
6. Country should belong to the approved list (USA, Canada, UK, Australia)
7. Signup date should be a valid datetime type
8. Table row count should be within the expected range (500–1000)

The dataset intentionally contains data quality issues, so all 8 validation
checks correctly failed, identifying the problems (duplicates, missing
values, invalid emails, out-of-range ages, invalid countries, malformed
dates, and an unexpected row count). Full breakdown in
[`assignment2_report.md`](assignment2_report.md).

## Pytest Results
- **Total Tests:** 29
- **Passed:** 29
- **Failed:** 0

## Data Docs
Great Expectations Data Docs have been generated as HTML documentation of
the validation process (see `gx/uncommitted/data_docs/` locally, or the
screenshot in the report).

## Author
Jaskaran Singh
