#!/bin/bash
set -e

# Apply database migrations
python manage.py migrate --noinput
python manage.py createsuperuser \
  --noinput \
  --username "$DJANGO_SUPERUSER_USERNAME" \
  --email "$DJANGO_SUPERUSER_EMAIL" || true
exec gunicorn mysite.wsgi:application --bind 0.0.0.0:8000