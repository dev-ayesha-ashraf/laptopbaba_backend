#!/bin/sh
set -e

# Wait for the database to become available when POSTGRES_HOST provided
if [ -n "$POSTGRES_HOST" ]; then
  echo "Waiting for database $POSTGRES_HOST:$POSTGRES_PORT..."
  until nc -z "$POSTGRES_HOST" "${POSTGRES_PORT:-5432}"; do
    sleep 1
  done
fi

# Run migrations and collectstatic
echo "Running migrations..."
python manage.py migrate --noinput

echo "Collecting static files..."
python manage.py collectstatic --noinput

# Execute the container command (gunicorn by default)
exec "$@"
