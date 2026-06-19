# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## About

A minimal Python greeter module used as a sandbox for practicing the Git + GitHub PR workflow.

## Commands

Run the greeter:
```bash
python greet.py
```

Run all tests:
```bash
python -m pytest test_greet.py
```

Run a single test:
```bash
python -m pytest test_greet.py::test_greet_basic
```

## Architecture

Two files make up the whole project:

- **`greet.py`** — exports `greet(name: str) -> str` and `greet_many(names: list[str]) -> list[str]`. `greet` raises `ValueError` on an empty name; `greet_many` delegates to it.
- **`test_greet.py`** — pytest tests covering both functions, including the empty-name error case.

Runtime has no external dependencies; tests require pytest.
