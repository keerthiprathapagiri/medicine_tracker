"""
Medicine Tracker - MySQL Setup Wizard
Helps you configure MySQL credentials interactively
"""

import os
import sys

def setup_mysql_config():
    """Interactive setup wizard for MySQL configuration."""
    print("\n" + "=" * 60)
    print("Medicine Tracker - MySQL Setup Wizard")
    print("=" * 60)
    
    print("\nYour MySQL server is running, but we need authentication.")
    print("If you don't know your MySQL root password, start MySQL without")
    print("password protection or contact your system administrator.")
    
    print("\nLeave blank for default values (press Enter).\n")
    
    host = input("MySQL Host [localhost]: ").strip() or 'localhost'
    port = input("MySQL Port [3306]: ").strip() or '3306'
    user = input("MySQL User [root]: ").strip() or 'root'
    password = input("MySQL Password (empty if none): ").strip()
    
    # Validate port is numeric
    try:
        port = int(port)
    except ValueError:
        print("ERROR: Port must be a number!")
        return False
    
    print("\n" + "-" * 60)
    print("Configuration:")
    print(f"  Host: {host}")
    print(f"  Port: {port}")
    print(f"  User: {user}")
    print(f"  Password: {'(empty)' if not password else '(provided)'}")
    print("-" * 60)
    
    # Test connection
    print("\nTesting connection...")
    try:
        import mysql.connector
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            port=port
        )
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()
        print(f"✓ Connection successful! MySQL {version[0]}")
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        print("\nPlease check your credentials and try again.")
        retry = input("\nRetry? (y/n): ").strip().lower()
        if retry == 'y':
            return setup_mysql_config()
        return False
    
    # Update configuration files
    print("\nUpdating configuration files...")
    
    # Update app.py
    app_config = f"'mysql+mysqlconnector://{user}:{password}@{host}:{port}/medicine_tracker'"
    update_app_config(app_config)
    
    # Update init_db.py
    update_init_db_config(host, user, password, port)
    
    print("✓ Configuration updated successfully!")
    print("\nYou can now run: python init_db.py")
    return True

def update_app_config(db_uri):
    """Update database URI in app.py"""
    app_file = 'app.py'
    with open(app_file, 'r') as f:
        content = f.read()
    
    # Replace database URI
    import re
    content = re.sub(
        r"app\.config\['SQLALCHEMY_DATABASE_URI'\] = '[^']*'",
        f"app.config['SQLALCHEMY_DATABASE_URI'] = {db_uri}",
        content
    )
    
    with open(app_file, 'w') as f:
        f.write(content)

def update_init_db_config(host, user, password, port):
    """Update MySQL config in init_db.py"""
    init_file = 'init_db.py'
    with open(init_file, 'r') as f:
        content = f.read()
    
    # Replace MYSQL_CONFIG
    import re
    config_str = f"""MYSQL_CONFIG = {{
    'host': '{host}',
    'user': '{user}',
    'password': '{password}',
    'port': {port}
}}"""
    
    content = re.sub(
        r"MYSQL_CONFIG = \{[^}]+\}",
        config_str,
        content,
        flags=re.DOTALL
    )
    
    with open(init_file, 'w') as f:
        f.write(content)

if __name__ == '__main__':
    if setup_mysql_config():
        sys.exit(0)
    else:
        sys.exit(1)
