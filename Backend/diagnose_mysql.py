"""
MySQL Connection Diagnostic Script
Helps identify and fix MySQL connection issues
"""

import mysql.connector
from mysql.connector import Error
import subprocess
import sys

def check_mysql_running():
    """Check if MySQL service is running on Windows."""
    print("\n1. Checking if MySQL service is running...")
    try:
        result = subprocess.run(
            ['powershell', '-Command', 'Get-Service MySQL* | Select-Object Name, Status'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.stdout:
            print("   " + result.stdout.strip())
            if 'Running' in result.stdout:
                print("   ✓ MySQL service is running")
                return True
            else:
                print("   ✗ MySQL service is NOT running")
                return False
        else:
            print("   ? Could not determine MySQL service status")
            return None
    except Exception as e:
        print(f"   ? Could not check service: {e}")
        return None

def test_connection(host, user, password='', port=3306):
    """Test MySQL connection with given credentials."""
    print(f"\n2. Testing MySQL connection...")
    print(f"   Host: {host}:{port}")
    print(f"   User: {user}")
    print(f"   Password: {'(empty)' if not password else '(provided)'}")
    
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            port=port
        )
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()
        print(f"   ✓ Connection successful!")
        print(f"   ✓ MySQL Version: {version[0]}")
        cursor.close()
        conn.close()
        return True
    except Error as err:
        print(f"   ✗ Connection failed: {err}")
        return False

def main():
    print("=" * 60)
    print("MySQL Connection Diagnostic")
    print("=" * 60)
    
    # Check if service is running
    service_running = check_mysql_running()
    
    if service_running == False:
        print("\n   FIX: Start MySQL service via Services (Win+R > services.msc)")
        print("        Look for 'MySQL' service and click 'Start'")
        sys.exit(1)
    
    # Test with common credentials
    credentials = [
        {'host': 'localhost', 'user': 'root', 'password': '', 'name': 'root (no password)'},
        {'host': '127.0.0.1', 'user': 'root', 'password': '', 'name': 'root@127.0.0.1 (no password)'},
        {'host': 'localhost', 'user': 'root', 'password': 'root', 'name': 'root (password: root)'},
        {'host': 'localhost', 'user': 'root', 'password': 'password', 'name': 'root (password: password)'},
    ]
    
    connected = False
    for cred in credentials:
        name = cred.pop('name')
        if test_connection(**cred):
            connected = True
            print(f"\n   Use this configuration in init_db.py:")
            print(f"   MYSQL_CONFIG = {{")
            print(f"       'host': '{cred['host']}',")
            print(f"       'user': '{cred['user']}',")
            print(f"       'password': '{cred['password']}',")
            print(f"       'port': {cred['port']}")
            print(f"   }}")
            break
    
    if not connected:
        print("\n" + "=" * 60)
        print("SOLUTIONS:")
        print("1. Make sure MySQL is running (check Win+R > services.msc)")
        print("2. If MySQL is running, check your root password")
        print("3. Edit init_db.py and update MYSQL_CONFIG with correct credentials")
        print("=" * 60)
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("Update init_db.py and app.py with the credentials above,")
    print("then run: python init_db.py")
    print("=" * 60)

if __name__ == '__main__':
    main()
