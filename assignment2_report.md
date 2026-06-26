# Assignment 2: Data Validation & Testing — Report

## 1. Great Expectations Validation Results

The `customer_data_expectations` suite (8 expectations) was run against
`data/customer_data.csv` (5,015 rows) via the `customer_data_checkpoint`
checkpoint. **Overall result: FAILED** (0/8 expectations passed), confirming
the dataset is messy as described in the assignment brief.

![GE validation results](GE%20validation%20results.png)

| Expectation | Column | Result | Unexpected count | Unexpected % |
|---|---|---|---|---|
| `expect_column_values_to_be_unique` | customer_id | FAIL | 568 | 11.68% |
| `expect_column_values_to_not_be_null` | customer_id | FAIL | 150 | 2.99% |
| `expect_column_values_to_be_between` (0–120) | age | FAIL | 384 | 7.89% |
| `expect_column_values_to_match_regex` | email | FAIL | 346 | 7.56% |
| `expect_column_values_to_not_be_null` (mostly=0.95) | salary | FAIL | 425 | 8.47% |
| `expect_column_values_to_be_in_set` | country | FAIL | 301 | 6.05% |
| `expect_column_values_to_be_of_type` (datetime64[ns]) | signup_date | FAIL | 5,001 | 100% |
| `expect_table_row_count_to_be_between` (500–1000) | (table) | FAIL | — | row count is 5,015 |

Raw results are saved in [`validation_summary.json`](validation_summary.json)
and the full interactive Data Docs are in
[`gx/uncommitted/data_docs/local_site/index.html`](gx/uncommitted/data_docs/local_site/index.html).

## 2. Data Quality Issues Found (with counts)

| Issue | Column(s) | Count | Notes |
|---|---|---|---|
| Missing values | customer_id | 150 | ~3.0% of rows |
| Missing values | age | 147 | ~2.9% of rows |
| Missing values | email | 438 | ~8.7% of rows |
| Missing values | salary | 425 | ~8.5% of rows |
| Missing values | country | 41 | ~0.8% of rows |
| Missing values | phone | 319 | ~6.4% of rows |
| Missing values | signup_date | 14 | ~0.3% of rows |
| Duplicate `customer_id` values | customer_id | 568 rows belong to a duplicate-id group (452 are repeats of an earlier id) | breaks uniqueness assumption |
| Fully duplicate rows | (all columns) | 15 | exact duplicate records |
| Out-of-range age (< 0 or > 120) | age | 384 | includes values such as -999, -25, 500, 999 |
| Invalid email format | email | 346 | malformed addresses, e.g. `@domain.com`, `invalid-email` |
| Invalid/unexpected country values | country | 301 | includes Germany, Spain, Mexico, India, Brazil, China, France, `InvalidCountry` |
| Non-USA/Canada/UK/Australia values specifically | country | ~301 (subset above) | values outside the allowed 4-country set |
| `signup_date` not parsed as datetime | signup_date | 5,001 of 5,015 (100%) | stored as string `M/D/YYYY` in the raw CSV, not a native datetime type |
| Row count outside expected 500–1000 range | (table) | 5,015 rows | dataset is ~5–10x larger than the expected range |


## 3. pytest Unit Test Results

29 tests covering `load_csv`, `clean_phone`, and `validate_email` in
[`tests/test_data_utils.py`](tests/test_data_utils.py) — **all 29 passed**.

![pytest results](pytest%20results.png)

```
============================= test session starts =============================
collected 29 items

tests/test_data_utils.py::TestLoadCsv::test_file_not_found PASSED
tests/test_data_utils.py::TestLoadCsv::test_empty_file PASSED
tests/test_data_utils.py::TestLoadCsv::test_successful_loading PASSED
tests/test_data_utils.py::TestCleanPhone::... (6 cases) PASSED
tests/test_data_utils.py::TestValidateEmail::... (14 cases) PASSED

============================= 29 passed in 1.64s ==============================
```

## 4. Reflection: Which Data Quality Issue Would Most Impact ML Model Performance?

Of all the issues found, **the duplicate `customer_id` records (568 rows /
~11.7%) combined with the 15 exact duplicate rows** would most damage a
downstream ML model.The real weight of the evidence, even doubles.
If there was an affected customer in training, then bias any train/test split (the same
It is possible for customer to bleed through both sets, giving falsely optimistic validation.
scores), or even descriptions of the underlying concepts or methods.scores), skew aggregate statistics (e.g. mean salary, country), or even descriptions of the underlying concepts or methods.
Feature engineering/imputation (distribution) Unlike missing
be corrected — are significantly more common.Values that are out of range, or out of range values that are visible and easy to detect and correct are vastly more common.
Be filtered or imputed explicitly — dups are easy to be missed without a.
dedicated check, and their impact (overfitting to over-represented records),
Data leakage (due to splits) is extremely subtle and can overestimate the model.
performance, where no one knows it was not optimal until the model fails the performance.
production. This is, in fact, the type of challenge Great Expectations'
The check `expect_column_values_to_be_unique` is made to detect problems automatically
Prior to the data reaching model, as part of an MLOps validation pipeline.
training.

## Files in this submission

- [`data_utils.py`](data_utils.py) — `load_csv`, `clean_phone`, `validate_email`
- [`setup_ge.py`](setup_ge.py) — GE datasource + expectation suite setup (Part 1 & 2)
- [`run_validation.py`](run_validation.py) — checkpoint run + Data Docs build (Part 3)
- [`tests/test_data_utils.py`](tests/test_data_utils.py) — pytest unit tests (Part 4)
- [`validation_summary.json`](validation_summary.json) — machine-readable validation results
- `gx/` — Great Expectations project (datasources, expectation suite, Data Docs, validation results)
