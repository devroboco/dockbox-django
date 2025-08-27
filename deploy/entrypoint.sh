#!/usr/bin/env bash
set -e

cd /app

echo "==> Esperando banco ficar disponível..."
python - <<'PY'
import os, sys, time
try:
    import psycopg2
except Exception:
    print("psycopg2 não instalado? verifique requirements.")
    sys.exit(1)

dburl = os.environ.get("DATABASE_URL", "")
if not dburl or not dburl.startswith(("postgres://","postgresql://")):
    print("DATABASE_URL não é Postgres; seguindo sem wait.")
    sys.exit(0)

for i in range(60):
    try:
        conn = psycopg2.connect(dburl)
        conn.close()
        print("Banco OK.")
        sys.exit(0)
    except Exception as e:
        print(f"Aguardando Postgres... ({i+1}/60) -> {e}")
        time.sleep(1)
print("Timeout esperando o banco.")
sys.exit(1)
PY

echo "==> Rodando migrações..."
python manage.py migrate --noinput

echo "==> Coletando estáticos..."
python manage.py collectstatic --noinput

echo "==> Subindo Gunicorn..."
exec gunicorn docbox.wsgi:application \
  --bind 0.0.0.0:8000 \
  --workers ${GUNICORN_WORKERS:-3} \
  --timeout ${GUNICORN_TIMEOUT:-60}
