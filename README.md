# Unit-tests

A tiny learning repository for practicing unit tests with pytest.

Contents
- `calc.py` - small arithmetic helpers (`add`, `divide`).
- `http_status.py` - mapping of HTTP status codes and `get_status_message` helper.
- `test_calc.py`, `test_http_status.py` - pytest unit tests (expanded for learning).

How to run the tests

1. Create a virtual environment (optional but recommended):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install pytest (if not already installed):

```bash
pip install pytest
```

3. Run the tests from the repository root:

```bash
pytest -q
```

Notes
- This repo is intentionally small and used for learning unit testing patterns, including parameterized tests and edge-case checks.

If you want, I can also add a GitHub Actions workflow to run tests on push.
