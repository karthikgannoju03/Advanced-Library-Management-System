# my_advanced_lib

Production-style educational Python library demonstrating advanced language features and professional testing practices.

## Overview

`my_advanced_lib` is designed to showcase:

- Decorators (retry, caching, timing, authentication, validation)
- Generators for lazy and memory-efficient data processing
- Context managers for safe resource lifecycle management
- Metaclass-based plugin registration and factory patterns
- Type hints and custom exceptions across public APIs
- Comprehensive automated testing and quality tooling

## Project Structure

```text
src/my_advanced_lib/
  core/
    decorators.py
    generators.py
    context_managers.py
    metaclasses.py
  utils/
    validators.py
    serializers.py
  cli.py
  exceptions.py
  types.py
tests/
examples/
docs/
```

## Requirements

- Python 3.11+
- pip

## Installation

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux
# source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
python -m pip install -e .
```

## Quick Start

```

### Python API Examples

```python
from my_advanced_lib.core.decorators import Cache, retry
from my_advanced_lib.core.generators import DataPipeline

cache = Cache(ttl=60)

@retry(max_attempts=3, delay=0.1)
@cache
def load_user(user_id: str) -> dict[str, str]:
    return {"id": user_id, "status": "ok"}

pipeline = DataPipeline().add_processor(lambda row: {**row, "processed": True})
```

## Testing and Coverage

Run the full test suite with coverage:

```bash
pytest --cov=src/my_advanced_lib --cov-report=term-missing
```

Run benchmark-style tests:

```bash
pytest tests/benchmarks.py -q
```

## Quality and Tooling

Configured tools:

- `black` (formatting)
- `isort` (import sorting)
- `mypy` (static type checking)
- `pytest` + `pytest-cov` (tests and coverage)
- `hypothesis` (property-based testing)
- `pre-commit` (local quality gate)



## CI/CD

GitHub Actions workflow is included at `.github/workflows/ci.yml` and runs linting, type checks, and tests for multiple Python versions.


