FROM python:3.11-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

WORKDIR /app

COPY pyproject.toml uv.lock README.md ./
RUN uv sync --frozen --no-install-project --all-groups

COPY src/ ./src/
COPY tests/ ./tests/
RUN uv sync --frozen --all-groups

CMD ["uv", "run", "--no-sync", "pytest", "-q"]
