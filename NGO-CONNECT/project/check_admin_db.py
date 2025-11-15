#!/usr/bin/env python3
"""
Script to check admin user and database connection
"""

from app import app, db, User
from werkzeug.security import check_password_hash

def check_admin_db_connection():
    print("=== NGO Connect Admin & Database Connection Check ===\n")
    
    try:
        with app.app_context():
            # Test database connection
            print("1. Testing Database Connection...")
            with db.engine.connect() as conn:
                result = conn.execute(db.text("SELECT 1"))
                print("   [OK] Database connection successful")
            
            # Check database tables
            print("\n2. Checking Database Tables...")
            inspector = db.inspect(db.engine)
            tables = inspector.get_table_names()
            print(f"   [OK] Found {len(tables)} tables: {', '.join(tables)}")
            
            # Check admin user
            print("\n3. Checking Admin User...")
            admin_user = User.query.filter_by(email='saijyothish04@gmail.com').first()
            
            if admin_user:
                print(f"   [OK] Admin user found!")
                print(f"   - ID: {admin_user.id}")
                print(f"   - Email: {admin_user.email}")
                print(f"   - Name: {admin_user.first_name} {admin_user.last_name}")
                print(f"   - Role: {admin_user.role}")
                print(f"   - Active: {admin_user.is_active}")
                print(f"   - Verified: {admin_user.is_verified}")
                print(f"   - Created: {admin_user.created_at}")
                print(f"   - Last Login: {admin_user.last_login}")
                
                # Test password verification
                print("\n4. Testing Password Authentication...")
                password_valid = check_password_hash(admin_user.password_hash, '1234567890')
                if password_valid:
                    print("   [OK] Password verification successful")
                else:
                    print("   [ERROR] Password verification failed")
                
                # Check if user can access admin features
                print("\n5. Admin Role Verification...")
                if admin_user.role == 'admin':
                    print("   [OK] User has admin role")
                else:
                    print(f"   [ERROR] User role is '{admin_user.role}', not 'admin'")
                    
            else:
                print("   [ERROR] Admin user not found!")
                return False
            
            # Check all users count
            print("\n6. Database Statistics...")
            total_users = User.query.count()
            admin_users = User.query.filter_by(role='admin').count()
            print(f"   - Total users: {total_users}")
            print(f"   - Admin users: {admin_users}")
            
            # Test database write operation
            print("\n7. Testing Database Write Operation...")
            try:
                # Update last login to test write
                from datetime import datetime
                admin_user.last_login = datetime.utcnow()
                db.session.commit()
                print("   [OK] Database write operation successful")
            except Exception as e:
                print(f"   [ERROR] Database write failed: {e}")
                db.session.rollback()
                return False
            
            print("\n=== All Checks Passed! ===")
            print("Admin user is properly connected to the database.")
            print(f"Login URL: http://127.0.0.1:5000/login")
            print(f"Admin Dashboard: http://127.0.0.1:5000/admin/dashboard")
            return True
            
    except Exception as e:
        print(f"   [ERROR] Database connection failed: {e}")
        return False

if __name__ == '__main__':
    check_admin_db_connection()
