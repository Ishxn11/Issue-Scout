# GitHub Issue Helper

Loads open issues from the [dlt](https://github.com/dlt-hub/dlt) repository into DuckDB, so you can find beginner-friendly ones to work on.

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install "dlt[duckdb]" requests
```

## Usage

```
python load_issues.py   # fetch issues and save them
python view.py          # list "good first issue" tasks
```

## Built with

Python, dlt, DuckDB

