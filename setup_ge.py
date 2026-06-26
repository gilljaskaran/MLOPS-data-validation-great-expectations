"""
Part 1 & 2: Initialize a Great Expectations project, configure a pandas
filesystem data source pointing at data/customer_data.csv, and build the
`customer_data_expectations` expectation suite with the eight required
expectations.
"""
import great_expectations as gx

DATASOURCE_NAME = "customer_data_source"
ASSET_NAME = "customer_data_asset"
SUITE_NAME = "customer_data_expectations"


def main():
    context = gx.get_context(mode="file", project_root_dir=".")

    if DATASOURCE_NAME in context.datasources:
        datasource = context.datasources[DATASOURCE_NAME]
    else:
        datasource = context.sources.add_pandas_filesystem(
            name=DATASOURCE_NAME, base_directory="data"
        )

    try:
        asset = datasource.get_asset(ASSET_NAME)
    except LookupError:
        asset = datasource.add_csv_asset(
            name=ASSET_NAME, batching_regex=r"customer_data\.csv"
        )

    batch_request = asset.build_batch_request()

    context.add_or_update_expectation_suite(SUITE_NAME)
    validator = context.get_validator(
        batch_request=batch_request, expectation_suite_name=SUITE_NAME
    )

    # 1. customer_id -- unique and not null
    validator.expect_column_values_to_be_unique("customer_id")
    validator.expect_column_values_to_not_be_null("customer_id")

    # 2. age -- between 0 and 120
    validator.expect_column_values_to_be_between("age", min_value=0, max_value=120)

    # 3. email -- valid format via regex
    validator.expect_column_values_to_match_regex(
        "email", r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    )

    # 4. salary -- present in at least 95% of rows
    validator.expect_column_values_to_not_be_null("salary", mostly=0.95)

    # 5. country -- restricted set of values
    validator.expect_column_values_to_be_in_set(
        "country", ["USA", "Canada", "UK", "Australia"]
    )

    # 6. signup_date -- datetime type
    validator.expect_column_values_to_be_of_type("signup_date", "datetime64[ns]")

    # 7. Overall row count -- between 500 and 1000
    validator.expect_table_row_count_to_be_between(min_value=500, max_value=1000)

    validator.save_expectation_suite(discard_failed_expectations=False)
    print(f"Saved expectation suite '{SUITE_NAME}' with "
          f"{len(validator.expectation_suite.expectations)} expectations.")


if __name__ == "__main__":
    main()
