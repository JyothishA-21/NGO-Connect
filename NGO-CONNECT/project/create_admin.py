#!/usr/bin/env python3
"""
Script to create an admin user for NGO Connect Platform
Based on ADMIN_DASHBOARD_DOCS.md
"""

from app import app, db, User
from werkzeug.security import generate_password_hash

def create_admin_user():
    with app.app_context():
        # Check if admin user already exists
        existing_admin = User.query.filter_by(email='saijyothish04@gmail.com').first()
        if existing_admin:
            print(f"Admin user with email 'saijyothish04@gmail.com' already exists!")
            print(f"User ID: {existing_admin.id}")
            print(f"Name: {existing_admin.first_name} {existing_admin.last_name}")
            print(f"Role: {existing_admin.role}")
            return
        
        # Create new admin user
        admin = User(
            first_name='Jyothish',
            last_name='Reddy',
            email='saijyothish04@gmail.com',
            password_hash=generate_password_hash('1234567890'),
            role='admin',
            is_verified=True,
            is_active=True
        )
        
        db.session.add(admin)
        db.session.commit()
        
        print("Admin user created successfully!")
        print(f"Email: {admin.email}")
        print(f"Name: {admin.first_name} {admin.last_name}")
        print(f"Role: {admin.role}")
        print(f"Password: 1234567890")
        print(f"\nYou can now login at: http://127.0.0.1:5000/login")
        print(f"Admin dashboard: http://127.0.0.1:5000/admin/dashboard")

if __name__ == '__main__':
    create_admin_user()
