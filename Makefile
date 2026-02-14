PYTHON ?= python3
VENV_PY := venv/bin/python

ifeq ($(OS),Windows_NT)
  PYTHON := python
  VENV_PY := venv/Scripts/python
endif

.PHONY: venv install run clean

venv:
	$(PYTHON) -m venv venv

install: venv
	$(VENV_PY) -m pip install --upgrade pip
	$(VENV_PY) -m pip install -r requirements.txt

run: install
	$(VENV_PY) app.py

clean:
	rm -rf venv
