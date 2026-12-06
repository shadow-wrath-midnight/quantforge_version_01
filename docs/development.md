# Development guide

## Local quality checks

```bash
ruff check .
ruff format --check .
mypy quantforge
pytest --cov=quantforge --cov-report=term-missing
```

## Contribution expectations

- Add tests for normal, boundary, and invalid inputs.
- Keep time alignment explicit; document whether values are known before or after a close.
- Avoid hidden network calls in unit tests.
- Preserve index and column labels in numerical outputs.
- Prefer deterministic fixtures and seeded random generators.
- Document assumptions before adding model complexity.
