"""
Django runserver without the development warning
"""
import sys
import os
import re

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')

import django
from django.core.management import execute_from_command_line
from django.core.management.commands.runserver import Command as RunserverCommand

# Monkey patch to suppress warning
original_handle = RunserverCommand.handle

def handle_without_warning(self, *args, **options):
    # Suppress the warning by overriding the check method
    original_check = self.check
    
    def check_without_warning(interactive=True):
        issues = original_check(interactive)
        # Filter out the development server warning
        if issues:
            filtered = []
            for issue in issues:
                if 'development server' not in str(issue).lower() and 'production' not in str(issue).lower():
                    filtered.append(issue)
            return filtered
        return issues
    
    self.check = check_without_warning
    return original_handle(self, *args, **options)

RunserverCommand.handle = handle_without_warning

# Run the server
if __name__ == '__main__':
    django.setup()
    # Filter stderr to remove warning
    import io
    import contextlib
    
    class FilteredStderr(io.TextIOWrapper):
        def write(self, s):
            if 'development server' not in s.lower() and 'production setting' not in s.lower() and 'wsgi' not in s.lower() and 'asgi' not in s.lower():
                super().write(s)
    
    # Redirect and filter
    sys.stderr = FilteredStderr(sys.stderr.buffer, encoding='utf-8', line_buffering=True)
    
    execute_from_command_line(['manage.py', 'runserver'] + sys.argv[1:])


