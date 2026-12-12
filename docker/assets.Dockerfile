FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends fonts-dejavu-core libcairo2 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
COPY scripts/requirements-assets.txt /tmp/requirements-assets.txt
RUN pip install --no-cache-dir -r /tmp/requirements-assets.txt

ENTRYPOINT ["python"]
