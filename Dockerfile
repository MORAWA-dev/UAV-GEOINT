FROM python:3.13.18-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/api \
    UAV_GEOINT_CATALOG=/data/catalog.json

RUN apt-get update \
    && apt-get install -y --no-install-recommends libexpat1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt requirements.lock.txt ./
COPY sdk ./sdk

RUN pip install --no-cache-dir -r requirements.lock.txt \
    && pip install --no-cache-dir --no-deps ./sdk \
    && pip check

COPY api ./api
COPY web ./web

RUN useradd --create-home --uid 10001 appuser \
    && chmod -R a+rX /app/sdk /app/api /app/web

USER appuser

WORKDIR /app/web

RUN python -c "import rasterio; import webapp; print('Application imports verified')"

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health',timeout=4).read()"

CMD ["python", "-m", "uvicorn", "webapp:app_factory", "--factory", "--host", "0.0.0.0", "--port", "8000"]
