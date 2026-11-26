#!/usr/bin/env python
"""Django's command-line utility for administrative tasks (root wrapper)."""
import os
import sys

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    ai_academy_dir = os.path.join(current_dir, 'ai-academy')
    if os.path.exists(ai_academy_dir):
        os.chdir(ai_academy_dir)
        sys.path.insert(0, ai_academy_dir)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
