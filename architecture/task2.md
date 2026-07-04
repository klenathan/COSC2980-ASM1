# Task 2 Architecture

## Goal

Build and deploy a Google App Engine application that uses BigQuery API client libraries to run the required analytics queries and display the results on a web page.

Running queries in the BigQuery console alone is not accepted. The deployed web app must execute or retrieve the query results through code.

## Recommended Stack

- Runtime: Python 3 on Google App Engine standard environment
- Web framework: Flask
- Analytics warehouse: Google BigQuery
- Client library: `google-cloud-bigquery`
- Templates: Server-rendered HTML table output

## Directory Shape

```text
Task 2/
  app.yaml
  main.py
  requirements.txt
  templates/
    index.html
  static/
    styles.css
  sql/
    query1_top_time_slots.sql
    query2_trade_deficit_countries.sql
    query3_service_surplus.sql
  scripts/
    load_dataset.py
```

## Cloud Resources

Record actual values once created:

- GCP project ID:
- App Engine region:
- BigQuery dataset:
- Main trade table:
- Services classification table:
- Country classification table:
- Deployed URL:

## Dataset

The assignment references `a1.zip`, containing:

- `gsquarterlySeptember20`
- `services_classification`
- `country_classification`

When the dataset is available:

1. Upload each CSV into BigQuery.
2. Confirm schemas and field names.
3. Update the SQL files to match the real column names.
4. Record table IDs in this document.

## App Configuration

Use environment variables or constants for:

- `GOOGLE_CLOUD_PROJECT`
- `BIGQUERY_DATASET`
- `TRADE_TABLE`
- `SERVICES_TABLE`
- `COUNTRY_TABLE`

Do not commit service account key files. Prefer Application Default Credentials locally and App Engine default service account in deployment.

## Routes

### `GET /`

Run or fetch all three required query result sets and display them as tables:

- Query 1: top 10 time slots by trade value
- Query 2: top 40 countries by goods trade deficit
- Query 3: top 25 services by service trade surplus

The page should include enough labels to make each result unambiguous during the demo.

### Optional `GET /health`

Return a simple status response so deployment can be checked quickly.

## Required Queries

### Query 1: Top 10 Time Slots By Trade Value

Output columns:

- `time_ref`
- `trade_value`

Definition:

- `trade_value = import_value + export_value`
- Sort by `trade_value` descending
- Limit 10

### Query 2: Top 40 Countries By Goods Trade Deficit

Output columns:

- `country_label`
- `product_type`
- `trade_deficit_value`
- `status`

Definition:

- `trade_deficit_value = import_value - export_value`
- Years from 2013 to 2015
- `status = 'F'`
- Goods only
- Sort by `trade_deficit_value` descending
- Limit 40

Join to `country_classification` to display full country names.

### Query 3: Top 25 Services By Trade Surplus

Output columns:

- `service_label`
- `trade_surplus_value`

Definition:

- `trade_surplus_value = export_value - import_value`
- Use the top 10 time slots from Query 1
- Use the top 40 countries from Query 2
- Services only
- Sort by `trade_surplus_value` descending
- Limit 25

Join to `services_classification` to display full service names.

## SQL Design Notes

- Prefer Common Table Expressions for Query 3 so the dependency on Query 1 and Query 2 is visible.
- Use fully qualified BigQuery table names or format them safely from configured project/dataset/table IDs.
- Confirm whether `time_ref` is stored as a string or integer before filtering years.
- Confirm whether import/export values need `SUM`, `SAFE_CAST`, or null handling.
- Use explicit aliases that match the assignment wording.

## Error Handling

During the demo, the app should not expose raw stack traces. If a query fails, show a concise error message and log the detailed exception.

## Completion Checklist

- CSV dataset is loaded into BigQuery.
- App uses BigQuery API client libraries.
- App is deployed to Google App Engine.
- Deployed page displays Query 1 results.
- Deployed page displays Query 2 results.
- Deployed page displays Query 3 results.
- SQL output columns match the assignment wording.
- App Engine service account has permission to read BigQuery tables.
