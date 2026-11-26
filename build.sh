#!/usr/bin/env bash
# Exit on error
set -o errexit

if [ -d "ai-academy" ]; then
  cd ai-academy
fi

# Install dependencies
pip install -r requirements.txt

# Convert static files
python manage.py collectstatic --no-input

# Run migrations (attempt during build, fallback to Procfile startup)
python manage.py migrate || echo "Database migration will run on container startup."
