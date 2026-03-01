"""
MySQL Configuration - Edit this file with your credentials
Then run: python init_db.py
"""

# MySQL Connection Credentials
# These values default to local settings but can be overridden
# via environment variables (necessary for deployment).
import os

MYSQL_HOST = os.environ.get('MYSQL_HOST', 'localhost')
MYSQL_USER = os.environ.get('MYSQL_USER', 'root')
MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD', '')
# port come from env as string; convert to int with a default
MYSQL_PORT = int(os.environ.get('MYSQL_PORT', 3306))

# Example usage for a cloud provider:
# export MYSQL_HOST=db.example.com
# export MYSQL_USER=user
# export MYSQL_PASSWORD=secret
# export MYSQL_PORT=3306

# Example if you have a password:
# MYSQL_PASSWORD = 'your_mysql_password'

# Once you find the correct password, save this file and run:
# python init_db.py

