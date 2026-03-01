# Reset MySQL Root Password - Windows Guide

Since you don't know your MySQL root password, follow these steps to reset it.

## Method 1: MySQL Configuration File (Easiest)

### Step 1: Stop MySQL Service
1. Press `Win+R` and type `services.msc`
2. Find `MySQL80` (or similar MySQL service)
3. Right-click → **Stop**
4. Wait for it to stop completely

### Step 2: Create MySQL Configuration File
Create a file named `mysql-init.txt` in your MySQL data directory:
- Default location: `C:\ProgramData\MySQL\MySQL Server 8.0\`
- Content (add this):
```
ALTER USER 'root'@'localhost' IDENTIFIED BY '';
FLUSH PRIVILEGES;
```

### Step 3: Start MySQL with Init File
1. Open **Command Prompt as Administrator**
2. Navigate to MySQL:
```bash
cd "C:\Program Files\MySQL\MySQL Server 8.0\bin"
```

3. Start MySQL with the init file:
```bash
mysqld --init-file="C:\ProgramData\MySQL\MySQL Server 8.0\mysql-init.txt"
```

4. If it says "MySQL is already running", it worked!

### Step 4: Restart MySQL Normally
1. Go back to Services
2. Restart `MySQL80` service

### Step 5: Test Connection
Open Command Prompt:
```bash
cd "C:\Program Files\MySQL\MySQL Server 8.0\bin"
mysql -u root
```

If it connects without asking for password, you're done!

---

## Method 2: Using MySQL Command Line (Alternative)

### Step 1: Stop MySQL
- Press `Win+R` → `services.msc`
- Right-click `MySQL80` → **Stop**

### Step 2: Start MySQL in Safe Mode
Open **Command Prompt as Administrator**:
```bash
cd "C:\Program Files\MySQL\MySQL Server 8.0\bin"
mysqld --skip-grant-tables
```
Leave this window open!

### Step 3: Open Another Command Prompt
In a NEW Command Prompt window:
```bash
cd "C:\Program Files\MySQL\MySQL Server 8.0\bin"
mysql -u root
```

### Step 4: Reset Password
Paste these commands one by one:
```sql
FLUSH PRIVILEGES;
ALTER USER 'root'@'localhost' IDENTIFIED BY '';
EXIT;
```

### Step 5: Restart MySQL Normally
- Close both Command Prompt windows
- Go to Services and restart `MySQL80`

---

## After Resetting Password

Once you've reset the password:

1. Update `Backend/mysql_config.py`:
```python
MYSQL_USER = 'root'
MYSQL_PASSWORD = ''
```

2. Run the database initialization:
```bash
cd Backend
python init_db.py
```

3. If successful, start the app:
```bash
python app.py
```

---

## If Still Having Issues

1. **Error: "mysqld: command not found"**
   - Add MySQL to PATH or use full path: `"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysqld"`

2. **Error: "Can't read init file"**
   - Check the path exists
   - Make sure the text file content is correct

3. **Still can't connect**
   - Uninstall and reinstall MySQL with a simple password
   - Or use SQLite instead (much easier alternative)

---

## Questions?

Your MySQL directory might be:
- `C:\Program Files\MySQL\MySQL Server 8.0` (most common)
- `C:\Program Files\MySQL\MySQL Server 5.7` (older version)
- `C:\Program Files (x86)\...` (32-bit)

Check if MySQL folder exists and adjust paths accordingly.
