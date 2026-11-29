# Orders Pipeline: Databricks CI/CD with GitHub Actions

Demo project for the article "Databricks and CI/CD with GitHub Actions".
It covers three CI/CD benefits:

1. **Automatic integration and deployment** – `.github/workflows/databricks-ci-cd.yml`
2. **Automatic testing (to some extent)** – `src/etl/transformations.py`, `tests/`, and the workflow's test job
3. **Same code across environments** – `databricks.yml` targets and `resources/orders_job.yml`

## Project structure

```
orders-pipeline/
├── databricks.yml                  # bundle + environment definitions   (Point 3)
├── resources/orders_job.yml        # Databricks job definition          (Point 3)
├── src/etl/transformations.py      # business logic                     (Point 2)
├── src/etl/main.py                 # job entry point                    (Point 3)
├── tests/test_transformations.py   # unit tests                         (Point 2)
└── .github/workflows/databricks-ci-cd.yml   # the pipeline              (Points 1 & 2)
```

## Run the tests locally

Requires Python 3.11+ and Java 17 (for local Spark).

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
ruff check src/ tests/
pytest -v
```

## Deploy manually (optional)

Install the [Databricks CLI](https://docs.databricks.com/dev-tools/cli/), then:

```bash
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run -t dev orders_etl
```

## Set up the GitHub pipeline

1. Replace the three workspace URLs in `databricks.yml` with your own.
2. Make sure each catalog has a `raw.orders` table with `order_id` and `customer_id` columns, and a `silver` schema.
3. In each Databricks workspace (staging and prod), create a **service principal** with an OAuth secret.
   Grant it permission to create jobs and to read/write the target catalog.
4. In GitHub, go to **Settings → Environments**, create `staging` and `production`, and add these secrets to each:
   - `DATABRICKS_CLIENT_ID`
   - `DATABRICKS_CLIENT_SECRET`
5. Push to GitHub. Pull requests run lint, tests and bundle validation; merges to `main` deploy to staging, run the job, then deploy to production.

## How the pipeline flows

| Event | What runs |
| --- | --- |
| Pull request to `main` | Lint → unit tests → bundle validate |
| Merge (push) to `main` | The above → deploy to staging → run job on staging → deploy to production |

Rollback management (Point 4) and quality gates with manual approval (Point 5) can be added on top of this project.
#test