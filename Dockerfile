# syntax=docker/dockerfile:1
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Dependências de sistema (psycopg2 etc.)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install -r requirements.txt

# Copia todo o projeto (manage.py e pastas)
COPY . .

# Permissão do entrypoint
RUN chmod +x deploy/entrypoint.sh

# Usuário não-root
#RUN useradd -m appuser
#USER appuser


EXPOSE 8000
ENTRYPOINT ["deploy/entrypoint.sh"]
