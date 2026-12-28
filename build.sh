#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python minikart/manage.py collectstatic --no-input
python minikart/manage.py migrate

if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ] && [ -n "$DJANGO_SUPERUSER_EMAIL" ]; then
  python minikart/manage.py createsuperuser --noinput || true
fi

