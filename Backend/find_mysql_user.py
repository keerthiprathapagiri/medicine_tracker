"""
MySQL User Discovery Tool
Helps identify your MySQL credentials
"""

import subprocess
import sys
import os

def try_mysql_cli():
    """Try to connect to MySQL using command line"""
    print("\n" + "=" * 60)
    print("Attempting to connect via MySQL Command Line...")
    print("=" * 60)
    
    try:
        # Try to list MySQL processes
        result = subprocess.run(
            ['powershell', '-Command', 'Get-Process mysqld -ErrorAction SilentlyContinue'],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if 'mysqld' in result.stdout:
            print("✓ MySQL process found")
        
        # Try to find MySQL installation
        mysql_paths = [
            'C:\\Program Files\\MySQL\\MySQL Server 8.0\\bin\\mysql.exe',
            'C:\\Program Files\\MySQL\\MySQL Server 5.7\\bin\\mysql.exe',
            'C:\\Program Files (x86)\\MySQL\\MySQL Server 8.0\\bin\\mysql.exe',
        ]
        
        mysql_exe = None
        for path in mysql_paths:
            if os.path.exists(path):
                mysql_exe = path
                break
        
        if mysql_exe:
            print(f"✓ Found MySQL: {mysql_exe}")
            print("\nTrying to connect as root (no password)...")
            
            result = subprocess.run(
                [mysql_exe, '-u', 'root', '-e', 'SELECT USER();'],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.returncode == 0:
                print("✓ Connected successfully!")
                print(f"  Output: {result.stdout}")
                return True
            else:
                if 'Access denied' in result.stderr:
                    print("✗ Access denied - root has a password")
                    print(f"  Error: {result.stderr}")
                else:
                    print(f"✗ Error: {result.stderr}")
                return False
        else:
            print("✗ MySQL command line tool not found")
            print("  Checked locations:")
            for path in mysql_paths:
                print(f"    - {path}")
            return False
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def main():
    print("=" * 60)
    print("MySQL User Discovery Tool")
    print("=" * 60)
    
    print("\nCommon MySQL usernames:")
    print("  • root (default)")
    print("  • root@localhost")
    print("  • localhost (for local connections)")
    print("  • admin")
    print("  • (empty/no user for local connections)")
    
    print("\nIf MySQL is running on localhost without a user/password:")
    print("  Username should be: root (or empty)")
    print("  Password should be: (empty)")
    
    try_mysql_cli()
    
    print("\n" + "=" * 60)
    print("RECOMMENDED SOLUTION:")
    print("=" * 60)
    print("""
Since you don't know your credentials, let's create a simple fix:

1. Try one of these common setups in mysql_config.py:

   Option A (Most Common):
   MYSQL_USER = 'root'
   MYSQL_PASSWORD = ''

   Option B (If Option A fails):
   MYSQL_USER = 'root'
   MYSQL_PASSWORD = 'root'

   Option C (Alternative):
   MYSQL_USER = 'root'
   MYSQL_PASSWORD = 'password'

2. Edit Backend/mysql_config.py and try each option

3. After each edit, run: python init_db.py

If none of these work, you may need to:
- Check with your system administrator
- Reset MySQL root password (see QUICK_START.md for Windows instructions)
- Reinstall MySQL without a password
""")
    
    print("=" * 60)

if __name__ == '__main__':
    main()
