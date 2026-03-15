.DEFAULT_GOAL := help

VENV = venv
BIN=$(VENV)/bin

.PHONY: help
help: # Show this help.
	@egrep -h '\s#\s' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?# "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

$(VENV): requirements-dev.txt # Creates/updates a venv.
	python -m venv $(VENV)
	$(BIN)/pip install --upgrade -r requirements-dev.txt
	touch $(VENV)

###############################################################################
# test
###############################################################################
.PHONY: sort
sort: $(VENV) # using isort.
	$(BIN)/isort src/main.py

.PHONY: format
format: $(VENV) # using black.
	$(BIN)/black src/main.py

.PHONY: lint
lint: $(VENV) # using flake8.
	$(BIN)/flake8 src/main.py

.PHONY: typing
typing: $(VENV) # using mypy.
	$(BIN)/mypy src/main.py

.PHONY: e2e
e2e: $(VENV) # tests using pytest.
	$(BIN)/pytest e2e/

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
