"""
Part 3: Run the customer_data_expectations suite against the messy dataset,
capture the validation results, and build the Great Expectations Data Docs
(HTML) so the results can be inspected and screenshotted.
"""
import json

import great_expectations as gx

DATASOURCE_NAME = "customer_data_source"
ASSET_NAME = "customer_data_asset"
SUITE_NAME = "customer_data_expectations"
CHECKPOINT_NAME = "customer_data_checkpoint"


def main():
    context = gx.get_context(mode="file", project_root_dir=".")

    datasource = context.datasources[DATASOURCE_NAME]
    asset = datasource.get_asset(ASSET_NAME)
    batch_request = asset.build_batch_request()

    checkpoint = context.add_or_update_checkpoint(
        name=CHECKPOINT_NAME,
        validations=[
            {
                "batch_request": batch_request,
                "expectation_suite_name": SUITE_NAME,
            }
        ],
    )

    result = checkpoint.run()

    context.build_data_docs()

    success = result["success"]
    print(f"\nValidation success: {success}")

    run_result = list(result["run_results"].values())[0]
    validation_result = run_result["validation_result"]

    summary = []
    for r in validation_result["results"]:
        cfg = r["expectation_config"]
        summary.append(
            {
                "expectation_type": cfg["expectation_type"],
                "column": cfg["kwargs"].get("column"),
                "success": r["success"],
                "unexpected_count": r["result"].get("unexpected_count"),
                "unexpected_percent": r["result"].get("unexpected_percent"),
                "element_count": r["result"].get("element_count"),
            }
        )

    def to_native(value):
        if hasattr(value, "item"):
            return value.item()
        return value

    summary = [{k: to_native(v) for k, v in s.items()} for s in summary]

    with open("validation_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print("\nPer-expectation results:")
    for s in summary:
        status = "PASS" if s["success"] else "FAIL"
        print(
            f"  [{status}] {s['expectation_type']} (column={s['column']}) "
            f"unexpected={s['unexpected_count']} "
            f"({s['unexpected_percent']}%)"
            if s["unexpected_count"] is not None
            else f"  [{status}] {s['expectation_type']} (column={s['column']})"
        )

    docs_sites = context.get_docs_sites_urls()
    for site in docs_sites:
        print(f"\nData Docs: {site['site_url']}")


if __name__ == "__main__":
    main()
