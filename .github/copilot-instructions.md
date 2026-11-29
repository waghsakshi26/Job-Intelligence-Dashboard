# Job Market Intelligence Dashboard

## Project overview

This repository contains a Job Market Intelligence Dashboard that analyzes job listings and labor-market trends.

## Architecture

- `backend/`: Python FastAPI API application
- `frontend/`: React web application
- `pipeline/`: data ingestion and transformation workflows
- `notebooks/`: exploratory data analysis and experiments
- `sql/`: database schema and analytical SQL
- `data/`: local datasets and generated data files
- `docs/`: project documentation

## Technology stack

- Python
- FastAPI
- pandas
- Hugging Face `datasets`
- PostgreSQL
- React
- Git

## Database configuration

Database settings must be read from environment variables. Use `.env.example` as the template and never commit real credentials.

Required variables:

- `DB_HOST`
- `DB_PORT`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`

## Development conventions

- Use clear, focused functions and keep API routes in the backend package.
- Keep raw source data in `data/raw/` and derived outputs outside source control when appropriate.
- Use pandas for tabular exploration and transformation.
- Use parameterized SQL and PostgreSQL-compatible types.
- Keep frontend and backend dependencies separate.
- Prefer environment variables over hard-coded configuration.
- Do not expose credentials or add real database values to source files.
