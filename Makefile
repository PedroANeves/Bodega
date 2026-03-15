.DEFAULT_GOAL := help

VENV = venv
BIN=$(VENV)/bin

.PHONY: help
help: # Show this help.
	@egrep -h '\s#\s' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?# "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

$(VENV): requirements.txt requirements-dev.txt # Creates/updates a venv.
	python -m venv $(VENV)
	$(BIN)/pip install --upgrade -r requirements-dev.txt
	touch $(VENV)

###############################################################################
# test
###############################################################################
.PHONY: test
test: sort format lint typing unit e2e # Runs full tests suites.
	$(BIN)/pytest --reverse tests/

.PHONY: sort
sort: $(VENV) # using isort.
	$(BIN)/isort src/ alembic/

.PHONY: format
format: $(VENV) # using black.
	$(BIN)/black src/ alembic/

.PHONY: lint
lint: $(VENV) # using flake8.
	$(BIN)/flake8 src/ alembic/

.PHONY: typing
typing: $(VENV) # using mypy.
	$(BIN)/mypy src/ alembic/

.PHONY: unit
unit: $(VENV) # tests using pytest.
	$(BIN)/pytest tests/

.PHONY: e2e
e2e: $(VENV) # tests using pytest.
	$(BIN)/pytest -vv e2e/

###############################################################################
# run
###############################################################################
.PHONY: migrate
migrate: # generates a new migration. Usage: make migrate m="add category column"
	$(BIN)/alembic revision --autogenerate -m "$(m)"

.PHONY: dev
dev: # runs dev environment.
	$(BIN)/alembic upgrade head
	$(BIN)/uvicorn src.main:app --reload
