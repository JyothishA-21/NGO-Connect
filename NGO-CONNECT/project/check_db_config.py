#!/usr/bin/env python3
"""
Script to check database configuration
"""

from app import app
import os

def check_db_config():
    print("=== Database Configuration Check ===\n")
    
    with app.app_context():
        # Show current database URL
        db_uri = app.config.get('SQLALCHEMY_DATABASE_URI')
        print(f"Database URI: {db_uri}")
        
        # Show if using SQLite or MySQL
        if db_uri.startswith('sqlite'):
            print("Database Type: SQLite")
            db_file = db_uri.replace('sqlite:///', '')
            print(f"Database File: {db_file}")
            
            # Check if file exists and size
            if os.path.exists(db_file):
                size = os.path.getsize(db_file)
                print(f"Database Size: {size:,} bytes ({size/1024:.1f} KB)")
            else:
                print("Database File: Not found")
                
        elif 'mysql' in db_uri:
            print("Database Type: MySQL")
            
        # Show environment variables
        print("\nEnvironment Variables:")
        env_vars = ['DATABASE_URL', 'SQLALCHEMY_DATABASE_URI', 'MYSQL_HOST', 'MYSQL_DB', 'MYSQL_USER']
        for var in env_vars:
            value = os.environ.get(var, 'Not set')
            if 'PASSWORD' in var:
                value = '***hidden***' if value != 'Not set' else 'Not set'
            print(f"  {var}: {value}")

if __name__ == '__main__':
    check_db_config()
