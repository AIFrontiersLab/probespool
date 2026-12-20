# Getting started

1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -e ".[dev]"`
3. `make test`
4. `python -m multi_task_fine_tuning run examples/requests/governed_query.json`
5. `python -m multi_task_fine_tuning serve` and `curl -s localhost:8080/v1/pipeline`
