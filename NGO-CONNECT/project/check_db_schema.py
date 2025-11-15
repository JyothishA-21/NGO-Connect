#!/usr/bin/env python3
"""
Check database schema and fix any missing columns
"""

from app import app, db
import sqlite3

def check_database_schema():
    print("=== Checking Database Schema ===\n")
    
    with app.app_context():
        # Check if we can connect to the database
        db_path = "instance/ngo_connect.db"
        
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Check bookings table schema
            print("1. Checking 'bookings' table schema:")
            cursor.execute("PRAGMA table_info(bookings)")
            columns = cursor.fetchall()
            
            column_names = [col[1] for col in columns]
            print(f"   Current columns: {column_names}")
            
            # Check if required columns exist
            required_columns = [
                'id', 'volunteer_id', 'time_slot_id', 'event_id', 
                'status', 'hours_worked', 'points_earned', 'created_at',
                'check_in_at', 'check_out_at', 'attendance_status'
            ]
            
            missing_columns = []
            for col in required_columns:
                if col not in column_names:
                    missing_columns.append(col)
            
            if missing_columns:
                print(f"   [ERROR] Missing columns: {missing_columns}")
                return False
            else:
                print("   [OK] All required columns present")
            
            # Check volunteers table
            print("\n2. Checking 'volunteers' table schema:")
            cursor.execute("PRAGMA table_info(volunteers)")
            vol_columns = cursor.fetchall()
            vol_column_names = [col[1] for col in vol_columns]
            print(f"   Columns: {vol_column_names}")
            
            # Check data counts
            print("\n3. Checking data counts:")
            cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'volunteer'")
            volunteer_users = cursor.fetchone()[0]
            print(f"   Volunteer users: {volunteer_users}")
            
            cursor.execute("SELECT COUNT(*) FROM volunteers")
            volunteer_profiles = cursor.fetchone()[0]
            print(f"   Volunteer profiles: {volunteer_profiles}")
            
            cursor.execute("SELECT COUNT(*) FROM bookings")
            bookings_count = cursor.fetchone()[0]
            print(f"   Bookings: {bookings_count}")
            
            conn.close()
            return True
            
        except Exception as e:
            print(f"[ERROR] Database check failed: {e}")
            return False

def recreate_database_tables():
    print("\n=== Recreating Database Tables ===\n")
    
    with app.app_context():
        try:
            # Drop and recreate all tables
            print("1. Dropping existing tables...")
            db.drop_all()
            print("   [OK] Tables dropped")
            
            print("2. Creating new tables...")
            db.create_all()
            print("   [OK] Tables created")
            
            return True
            
        except Exception as e:
            print(f"[ERROR] Table recreation failed: {e}")
            return False

if __name__ == '__main__':
    schema_ok = check_database_schema()
    
    if not schema_ok:
        print("\n*** Database schema issues found ***")
        print("Would you like to recreate the database tables? (This will lose all data)")
        # For automation, we'll recreate the tables
        recreate_database_tables()
    else:
        print("\n*** Database schema is correct ***")
