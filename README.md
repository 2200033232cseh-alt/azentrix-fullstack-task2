# Mini Lakehouse Architecture Project

## Project Overview

This project is a Mini Lakehouse Architecture built using Python.  
The pipeline extracts user data from a REST API, stores raw JSON data,
processes and transforms the data, loads it into SQLite database,
and generates analytics dashboards.

---

## Architecture

API Data
↓
Raw Data Layer (JSON)
↓
Processed Data Layer (CSV)
↓
SQLite Database
↓
Analytics Dashboard

---

## Technologies Used

- Python
- Pandas
- Requests
- SQLite
- SQLAlchemy
- APScheduler
- Matplotlib
- Git & GitHub

---

## Pipeline Flow

1. Extract data from REST API
2. Store raw JSON data
3. Transform and clean data
4. Save processed CSV
5. Load into SQLite database
6. Generate analytics dashboard
7. Automate pipeline using scheduler

---

## How to Run

### Step 1 — Activate Virtual Environment

```bash
source venv/bin/activate
```

### Step 2 — Run Pipeline

```bash
python3 main.py
```

### Step 3 — Run Scheduler

```bash
python3 scripts/scheduler.py
```

---

## Scheduler

The APScheduler automatically runs the pipeline every 24 hours.

---

## Dashboard

Analytics dashboard generates visualization charts from processed data.

Generated chart:
- Email Domain Distribution

---

## GitHub

Project Repository:

https://github.com/2200033232cseh-alt/azentrix-fullstack-task1