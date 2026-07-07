.PHONY: help install install-dev test lint format clean run-basic run-github run-process

help:
	@echo "Available commands:"
	@echo "  make install       - Install dependencies"
	@echo "  make install-dev   - Install dependencies with dev tools"
	@echo "  make test          - Run tests"
	@echo "  make test-cov      - Run tests with coverage"
	@echo "  make lint          - Run linting"
	@echo "  make format        - Format code"
	@echo "  make clean         - Clean up temporary files"
	@echo "  make run-basic     - Run basic example"
	@echo "  make run-github    - Run GitHub fetch example"
	@echo "  make run-process   - Run data processing example"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt
	lint-installs:
		pip install flake8 black isort

test:
	pytest tests/

test-cov:
	pytest --cov=src tests/

lint:
	flake8 src/ tests/ examples/

format:
	black src/ tests/ examples/
	isort src/ tests/ examples/

clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .coverage htmlcov dist build *.egg-info

run-basic:
	python examples/basic_fetch.py

run-github:
	python examples/github_fetch.py

run-process:
	python examples/process_data.py
