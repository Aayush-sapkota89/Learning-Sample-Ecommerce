#!/usr/bin/env python
import os
import sys
import subprocess

def main():
    # Set Django settings module
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
    
    # Run migrations
    print("Running migrations...")
    subprocess.run([sys.executable, 'manage.py', 'migrate'], check=True)
    
    # Populate sample data
    print("Populating sample data...")
    subprocess.run([sys.executable, 'populate_data.py'], check=True)
    
    # Create superuser if it doesn't exist
    print("Creating superuser...")
    subprocess.run([
        sys.executable, 'manage.py', 'shell', '-c',
        "from django.contrib.auth.models import User; User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin', 'admin@example.com', 'admin123')"
    ], check=True)
    
    # Start development server
    print("Starting Django development server...")
    subprocess.run([sys.executable, 'manage.py', 'runserver', '0.0.0.0:8000'])

if __name__ == '__main__':
    main()