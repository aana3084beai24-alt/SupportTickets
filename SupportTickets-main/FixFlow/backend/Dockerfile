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

# Remove UTF-8 BOM and exclude Windows-only dependency
RUN python -c "from pathlib import Path; p=Path('requirements.txt'); lines=p.read_text(encoding='utf-16').splitlines(); Path('/tmp/requirements.txt').write_text('\n'.join(line for line in lines if not line.strip().lower().startswith('pywin32=='))+'\n', encoding='utf-8')" && pip install --no-cache-dir -r /tmp/requirements.txt

COPY . .

EXPOSE 8000
EXPOSE 10000

CMD ["sh", "-c", "alembic upgrade head && uvicorn main:app --host 0.0.0.0 --port ${PORT:-10000}"]