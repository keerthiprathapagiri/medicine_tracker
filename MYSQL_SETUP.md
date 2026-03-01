# MySQL Database Setup Guide

## Prerequisites
- MySQL Server installed and running on localhost:3306
- Default MySQL user: `root` with no password (or update credentials in files)

## Setup Steps

### 1. Verify MySQL is Running
```bash
# On Windows, MySQL should be running as a service
# You can check Services by pressing Win+R and typing "services.msc"
```

### 2. Install Python Dependencies
```bash
cd "c:\Users\user\Desktop\Medicine Tracker"
python -m pip install -r requirements.txt
```

### 3. Initialize the Database
```bash
cd Backend
python init_db.py
```

This script will:
- Create the `medicine_tracker` database
- Create the `users` and `medicines` tables

**Expected Output:**
```
==================================================
Medicine Tracker - Database Initialization
==================================================

Step 1: Creating database...
✓ Database 'medicine_tracker' created or already exists.

Step 2: Creating tables...
✓ All tables created successfully.

==================================================
Database initialization completed successfully!
==================================================
```

### 4. Run the Flask Application
```bash
cd Backend
python app.py
```

The app will be available at: **http://127.0.0.1:5000**

## Database Configuration

If you need to use different MySQL credentials, edit the connection string in `Backend/app.py`:

```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://username:password@host:port/database_name'
```

### Example with custom credentials:
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:mypassword@localhost:3306/medicine_tracker'
```

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);
```

### Medicines Table
```sql
CREATE TABLE medicines (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    expiry VARCHAR(255) NOT NULL,
    stock INT NOT NULL
);
```

## Troubleshooting

### Error: Can't connect to MySQL server
- Ensure MySQL is running
- Check connection credentials in `app.py`
- Verify MySQL is listening on localhost:3306

### Error: Database medicine_tracker doesn't exist
- Run `python init_db.py` from the Backend directory

### Error: Table doesn't exist
- Run `python init_db.py` to create/recreate tables

## CSV Migration
The old CSV files (`users.csv`, `medicines.csv`) are no longer used. All data is now stored in MySQL.
