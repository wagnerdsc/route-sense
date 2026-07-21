# RouteSense generator image (offline synthetic data).

FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-cache-dir .

WORKDIR /work
ENTRYPOINT ["python", "-m", "routesense_generator"]
CMD ["--help"]
