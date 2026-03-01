# QUICK START GUIDE

## Current Status
- ✓ Python packages installed
- ✓ MySQL service is running
- ✗ MySQL authentication required

## Next Steps

### Option 1: If you know your MySQL root password

1. Open `Backend/mysql_config.py`
2. Update the password field:
   ```python
   MYSQL_PASSWORD = 'your_actual_password'  # Replace with your password
   ```
3. Save the file
4. Run the initialization:
   ```bash
   cd Backend
   python init_db.py
   ```

### Option 2: Reset MySQL root password (Windows)

If you forgot your MySQL root password:

1. Stop MySQL Service:
   - Press `Win+R`, type `services.msc`
   - Find `MySQL80` (or similar), right-click → Stop

2. Start MySQL without password protection:
   - Open Command Prompt as Administrator
   - Navigate to MySQL bin folder (usually `C:\Program Files\MySQL\MySQL Server 8.0\bin`)
   - Run: `mysqld --skip-grant-tables`

3. In another Command Prompt:
   - Run: `mysql -u root`
   - Execute:
     ```sql
     FLUSH PRIVILEGES;
     ALTER USER 'root'@'localhost' IDENTIFIED BY '';
     EXIT;
     ```

4. Restart MySQL normally from Services

5. Then update `mysql_config.py` with empty password and run `init_db.py`

### Option 3: Contact your System Administrator

If MySQL was set up by someone else, ask them for the root password or ask them to run the setup.

## Troubleshooting

**Q: "Access denied for user 'root'@'localhost'"**
- Your MySQL root account has a password
- Update `mysql_config.py` with the correct password

**Q: "Can't connect to MySQL server"**
- MySQL might not be running
- Check Services (Win+R > services.msc) for MySQL service
- Start the MySQL service if it's stopped

**Q: "Unknown database 'medicine_tracker'"**
- This is normal on first run
- Run `python init_db.py` to create the database

## Files Modified
- `Backend/app.py` - Now uses MySQL instead of CSV
- `requirements.txt` - Updated with compatible versions
- `Backend/init_db.py` - Database initialization script
- `Backend/mysql_config.py` - Your MySQL credentials (EDIT THIS)

## Once MySQL is Configured

After setting up MySQL credentials:

```bash
cd Backend
python init_db.py
python app.py
```

Then open: http://127.0.0.1:5000
