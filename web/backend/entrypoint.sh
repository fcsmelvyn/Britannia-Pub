#!/bin/sh
set -e

python manage.py migrate --noinput
python manage.py collectstatic --noinput -v0

# Crée le compte admin du patron au premier démarrage (si défini dans .env)
if [ -n "$DJANGO_SUPERUSER_USERNAME" ]; then
    python manage.py createsuperuser --noinput 2>/dev/null || true
fi

# Importe le contenu du site actuel au premier démarrage (sans effet ensuite)
if [ -d "$SEED_IMAGES_DIR" ]; then
    python manage.py import_site || true
fi

exec gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 3 --timeout 120 --access-logfile -
