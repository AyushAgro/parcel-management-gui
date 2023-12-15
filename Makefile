.PHONY: help install install-dev test lint format clean build dist

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install the package
	pip install -e .

install-dev: ## Install development dependencies
	pip install -e ".[dev]"

test: ## Run tests
	pytest

lint: ## Run linting
	flake8 parcel_manager.py
	mypy parcel_manager.py

format: ## Format code with black
	black parcel_manager.py

clean: ## Clean build artifacts
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	find . -type d -name __pycache__ -delete
	find . -type f -name "*.pyc" -delete

build: ## Build the package
	python setup.py sdist bdist_wheel

dist: clean build ## Create distribution
	@echo "Distribution created in dist/"

run: ## Run the application
	python parcel_manager.py

check: lint test ## Run all checks
	@echo "All checks passed!"

.PHONY: install install-dev test lint format clean build dist run check 