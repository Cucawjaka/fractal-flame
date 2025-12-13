.PHONY: check lint format
PYTHONPATH = PYTHONPATH=./
RUN = $(PYTHONPATH) poetry run
TEST = $(RUN) pytest $(arg)
POETRY_RUN = poetry run

# Run ruff check and fix automatically
.PHONY: lint
lint: ## Run linters in format mode
	$(POETRY_RUN) black ./src ./tests
	$(POETRY_RUN) ruff check ./src ./tests/unit ./tests/benchmarks
	$(POETRY_RUN) pytest --dead-fixtures --dup-fixtures

# Run ruff format
format:
	black .


.PHONY: test
test: ## Runs pytest with coverage
	$(TEST) tests/unit --cov=src --cov-report term