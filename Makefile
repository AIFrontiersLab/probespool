.PHONY: install test test-fast lint bench run serve docker clean

install:
	pip install -e ".[dev]"

test:
	python -m pytest

test-fast:
	python -m pytest tests/unit

lint:
	ruff check src tests

bench:
	PYTHONPATH=src python benchmarks/bench_pipeline.py

run:
	PYTHONPATH=src python -m multi_task_fine_tuning run examples/requests/governed_query.json

serve:
	PYTHONPATH=src python -m multi_task_fine_tuning serve

docker:
	docker build -t multi-task-fine-tuning:local .

clean:
	rm -rf .pytest_cache build dist *.egg-info var
