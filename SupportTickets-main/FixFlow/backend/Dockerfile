
FROM python:3.13-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1
ENV PIP_DEFAULT_TIMEOUT=120
ENV PIP_RETRIES=10

# Install CPU-only PyTorch
RUN pip install --retries 10 --timeout 120 torch==2.14.1 \
    --index-url https://download.pytorch.org/whl/cpu

# Install application dependencies
COPY requirements-docker.txt .

RUN pip install -r requirements-docker.txt

# Copy application source and model artifacts
COPY . .

EXPOSE 8000

CMD ["sh", "-c", "alembic upgrade head && uvicorn main:app --host 0.0.0.0 --port 8000"]
