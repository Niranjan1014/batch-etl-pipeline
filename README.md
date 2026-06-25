# Batch ETL Pipeline with Airflow & PostgreSQL

A production-style batch ETL pipeline that extracts daily cryptocurrency market data from the CoinGecko public API, transforms it using Python/Pandas, and loads it into a PostgreSQL data warehouse modeled with a star schema.

## Architecture

```
CoinGecko API → Extract (Python) → Transform (Pandas) → Load (PostgreSQL)
                       ↑
               Apache Airflow DAG orchestration
                       ↓
              Docker Compose environment
```

## Tech Stack

- **Orchestration:** Apache Airflow
- **Language:** Python 3.10+
- **Data Processing:** Pandas
- **Database:** PostgreSQL
- **Containerization:** Docker Compose
- **API:** CoinGecko (no auth required)

## Data Model (Star Schema)

```
fact_prices
├── coin_id (FK → dim_coins)
├── date_id (FK → dim_date)
├── price_usd
├── market_cap
├── volume_24h
└── price_change_pct

dim_coins
├── coin_id (PK)
├── symbol
├── name
└── category

dim_date
├── date_id (PK)
├── full_date
├── day, month, year, quarter
└── is_weekend
```

## Project Structure

```
batch-etl-pipeline/
├── dags/
│   └── crypto_etl_dag.py        # Airflow DAG definition
├── etl/
│   ├── extract/
│   │   └── coingecko_api.py     # API extraction logic
│   ├── transform/
│   │   └── transformer.py       # Pandas transformations
│   └── load/
│       └── postgres_loader.py   # DB loading with idempotency
├── sql/
│   ├── schema/
│   │   └── create_tables.sql    # DDL for star schema
│   ├── views/
│   │   └── analytics_views.sql  # Daily price change %, top gainers
│   └── queries/
│       └── sample_queries.sql
├── docker/
│   └── docker-compose.yml       # Airflow + PostgreSQL setup
├── tests/
│   └── test_transformer.py
├── docs/
│   └── architecture.png
├── .env.example
├── requirements.txt
└── README.md
```

## Setup & Run

```bash
# Clone the repo
git clone https://github.com/Niranjan1014/batch-etl-pipeline.git
cd batch-etl-pipeline

# Set up environment
cp .env.example .env

# Start services
docker compose up -d

# Access Airflow UI
open http://localhost:8080
# Default credentials: airflow / airflow

# Trigger the DAG manually
airflow dags trigger crypto_etl_dag
```

## Features

- Extracts top 100 coins daily from CoinGecko API
- Star schema with `fact_prices`, `dim_coins`, `dim_date`
- Idempotency checks to prevent duplicate loads
- Retry logic and `on_failure_callback` email alerts
- Analytical SQL views: daily price change %, top 10 gainers
- Fully containerized with Docker Compose
