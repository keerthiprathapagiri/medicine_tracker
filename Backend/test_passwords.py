"""
MySQL Password Cracker (Testing Common Passwords)
Tries common MySQL root passwords to find the correct one
"""

import mysql.connector
from mysql.connector import Error

# Common MySQL passwords to try
COMMON_PASSWORDS = [
    '',              # No password
    'root',          # Password is same as username
    'password',      # Common password
    '12345',         # Common numeric password
    '123456',        # Very common
    'admin',         # Admin password
    'mysql',         # Related to MySQL
    'root123',       # Root + numbers
    'password123',   # Password + numbers
    'admin123',      # Admin + numbers
]

def test_password(host, user, password, port=3306):
    """Test if a password works"""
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
        cursor.close()
        conn.close()
        return True, version[0]
    except Error as e:
        return False, str(e)

def main():
    print("=" * 60)
    print("MySQL Root Password Tester")
    print("=" * 60)
    print(f"\nTesting {len(COMMON_PASSWORDS)} common passwords...\n")
    
    host = 'localhost'
    user = 'root'
    port = 3306
    
    found = False
    for i, password in enumerate(COMMON_PASSWORDS, 1):
        pwd_display = f"'{password}'" if password else "(empty)"
        print(f"{i:2}. Testing password: {pwd_display:20} ", end='', flush=True)
        
        success, result = test_password(host, user, password, port)
        
        if success:
            print("✓ SUCCESS!")
            print(f"\n{'=' * 60}")
            print("FOUND IT!")
            print(f"{'=' * 60}")
            print(f"Hostname: {host}")
            print(f"Username: {user}")
            print(f"Password: {pwd_display}")
            print(f"MySQL Version: {result}")
            print(f"{'=' * 60}")
            print("\nUpdate Backend/mysql_config.py:")
            print(f"  MYSQL_PASSWORD = '{password}'")
            print("\nThen run: python init_db.py")
            print(f"{'=' * 60}\n")
            found = True
            break
        else:
            print("✗")
    
    if not found:
        print(f"\n{'=' * 60}")
        print("PASSWORD NOT FOUND")
        print(f"{'=' * 60}")
        print("\nNone of the common passwords worked.")
        print("\nOptions:")
        print("1. Try to remember your MySQL password")
        print("2. Ask your system administrator")
        print("3. Reset MySQL root password:")
        print("   - Stop MySQL from Services")
        print("   - Run: mysqld --skip-grant-tables")
        print("   - Connect and reset password")
        print("4. Reinstall MySQL and set it up without a password")
        print(f"{'=' * 60}\n")

if __name__ == '__main__':
    main()
