#!/usr/bin/env python3
"""
Populate database with sample data after schema recreation
"""

from app import app, db, User, NGO, Volunteer, Donor, Event, TimeSlot, Booking, AdminRole, AdminUserRole
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import json

def populate_sample_data():
    print("=== Populating Sample Data ===\n")
    
    with app.app_context():
        try:
            # 1. Create Admin User
            print("1. Creating Admin User...")
            admin_user = User(
                first_name='Jyothish',
                last_name='Reddy', 
                email='saijyothish04@gmail.com',
                password_hash=generate_password_hash('1234567890'),
                role='admin',
                is_verified=True,
                is_active=True
            )
            db.session.add(admin_user)
            
            # 2. Create Sample NGOs
            print("2. Creating Sample NGOs...")
            ngos_data = [
                {
                    'email': 'ngo1@example.com',
                    'password': 'password123',
                    'first_name': 'NGO1',
                    'last_name': 'Manager',
                    'org_name': 'Green Earth Foundation',
                    'description': 'Environmental conservation and sustainability',
                    'city': 'Mumbai',
                    'state': 'Maharashtra',
                    'category': 'Environment'
                },
                {
                    'email': 'ngo2@example.com', 
                    'password': 'password123',
                    'first_name': 'NGO2',
                    'last_name': 'Manager',
                    'org_name': 'Education for All',
                    'description': 'Providing quality education to underprivileged children',
                    'city': 'Delhi',
                    'state': 'Delhi',
                    'category': 'Education'
                },
                {
                    'email': 'ngo3@example.com',
                    'password': 'password123', 
                    'first_name': 'NGO3',
                    'last_name': 'Manager',
                    'org_name': 'Health Care Initiative',
                    'description': 'Healthcare services for rural communities',
                    'city': 'Bangalore',
                    'state': 'Karnataka',
                    'category': 'Healthcare'
                }
            ]
            
            ngo_objects = []
            for ngo_data in ngos_data:
                # Create user
                ngo_user = User(
                    email=ngo_data['email'],
                    password_hash=generate_password_hash(ngo_data['password']),
                    role='ngo',
                    first_name=ngo_data['first_name'],
                    last_name=ngo_data['last_name'],
                    is_verified=True,
                    is_active=True
                )
                db.session.add(ngo_user)
                db.session.flush()  # Get the ID
                
                # Create NGO profile
                ngo = NGO(
                    user_id=ngo_user.id,
                    organization_name=ngo_data['org_name'],
                    description=ngo_data['description'],
                    city=ngo_data['city'],
                    state=ngo_data['state'],
                    category=ngo_data['category'],
                    is_verified=True
                )
                db.session.add(ngo)
                ngo_objects.append(ngo)
            
            # 3. Create Sample Volunteers
            print("3. Creating Sample Volunteers...")
            volunteers_data = [
                {
                    'email': 'volunteer1@example.com',
                    'password': 'password123',
                    'first_name': 'John',
                    'last_name': 'Smith',
                    'skills': ['Teaching', 'Computer Skills'],
                    'interests': ['Education', 'Technology']
                },
                {
                    'email': 'volunteer2@example.com',
                    'password': 'password123', 
                    'first_name': 'Sarah',
                    'last_name': 'Johnson',
                    'skills': ['Healthcare', 'Nursing'],
                    'interests': ['Healthcare', 'Community Service']
                },
                {
                    'email': 'saijyothish21@gmail.com',
                    'password': '1234567890',
                    'first_name': 'Jyothish',
                    'last_name': 'Alluru', 
                    'skills': ['Programming', 'Web Development'],
                    'interests': ['Technology', 'Education']
                }
            ]
            
            volunteer_objects = []
            for vol_data in volunteers_data:
                # Create user
                vol_user = User(
                    email=vol_data['email'],
                    password_hash=generate_password_hash(vol_data['password']),
                    role='volunteer',
                    first_name=vol_data['first_name'],
                    last_name=vol_data['last_name'],
                    is_verified=True,
                    is_active=True
                )
                db.session.add(vol_user)
                db.session.flush()
                
                # Create volunteer profile
                volunteer = Volunteer(
                    user_id=vol_user.id,
                    skills=json.dumps(vol_data['skills']),
                    interests=json.dumps(vol_data['interests']),
                    bio=f"Passionate volunteer interested in {', '.join(vol_data['interests'])}",
                    total_hours=0,
                    total_points=0
                )
                db.session.add(volunteer)
                volunteer_objects.append(volunteer)
            
            # 4. Create Sample Events
            print("4. Creating Sample Events...")
            db.session.flush()  # Ensure NGOs have IDs
            
            events_data = [
                {
                    'title': 'Tree Plantation Drive',
                    'description': 'Join us for a community tree plantation event',
                    'location': 'Central Park, Mumbai',
                    'category': 'Environment',
                    'start_date': datetime.now() + timedelta(days=7),
                    'end_date': datetime.now() + timedelta(days=7, hours=4),
                    'ngo_index': 0
                },
                {
                    'title': 'Teaching Workshop',
                    'description': 'Volunteer to teach underprivileged children',
                    'location': 'Community Center, Delhi',
                    'category': 'Education', 
                    'start_date': datetime.now() + timedelta(days=14),
                    'end_date': datetime.now() + timedelta(days=14, hours=6),
                    'ngo_index': 1
                },
                {
                    'title': 'Health Checkup Camp',
                    'description': 'Free health checkups for rural communities',
                    'location': 'Village Health Center, Karnataka',
                    'category': 'Healthcare',
                    'start_date': datetime.now() + timedelta(days=21),
                    'end_date': datetime.now() + timedelta(days=21, hours=8),
                    'ngo_index': 2
                }
            ]
            
            event_objects = []
            for event_data in events_data:
                event = Event(
                    ngo_id=ngo_objects[event_data['ngo_index']].id,
                    title=event_data['title'],
                    description=event_data['description'],
                    location=event_data['location'],
                    category=event_data['category'],
                    start_date=event_data['start_date'],
                    end_date=event_data['end_date'],
                    max_volunteers=20,
                    is_active=True
                )
                db.session.add(event)
                event_objects.append(event)
            
            # 5. Create Time Slots for Events
            print("5. Creating Time Slots...")
            db.session.flush()  # Ensure events have IDs
            
            time_slot_objects = []
            for event in event_objects:
                # Create 2 time slots per event
                slot1 = TimeSlot(
                    event_id=event.id,
                    start_time=event.start_date,
                    end_time=event.start_date + timedelta(hours=2),
                    max_volunteers=10
                )
                slot2 = TimeSlot(
                    event_id=event.id,
                    start_time=event.start_date + timedelta(hours=2),
                    end_time=event.end_date,
                    max_volunteers=10
                )
                db.session.add(slot1)
                db.session.add(slot2)
                time_slot_objects.extend([slot1, slot2])
            
            # 6. Create Sample Bookings
            print("6. Creating Sample Bookings...")
            db.session.flush()  # Ensure time slots have IDs
            
            # Create some bookings for the volunteers
            if volunteer_objects and time_slot_objects:
                for i, volunteer in enumerate(volunteer_objects[:2]):  # First 2 volunteers
                    for j, time_slot in enumerate(time_slot_objects[:2]):  # First 2 time slots
                        booking = Booking(
                            volunteer_id=volunteer.id,
                            time_slot_id=time_slot.id,
                            event_id=time_slot.event_id,
                            status='confirmed',
                            hours_worked=0,
                            points_earned=0,
                            attendance_status='pending'
                        )
                        db.session.add(booking)
            
            # 7. Create Admin Roles
            print("7. Creating Admin Roles...")
            super_admin_role = AdminRole(
                name='super_admin',
                description='Full administrative access to all system features',
                permissions=json.dumps({
                    'manage_users': True,
                    'create_users': True,
                    'delete_users': True,
                    'manage_ngos': True,
                    'manage_events': True,
                    'manage_donations': True,
                    'manage_content': True,
                    'manage_roles': True,
                    'view_audit_logs': True,
                    'system_settings': True
                })
            )
            db.session.add(super_admin_role)
            db.session.flush()
            
            # Assign super admin role to admin user
            admin_user_role = AdminUserRole(
                user_id=admin_user.id,
                role_id=super_admin_role.id,
                assigned_by=admin_user.id
            )
            db.session.add(admin_user_role)
            
            # Commit all changes
            db.session.commit()
            
            print("\n=== Sample Data Created Successfully! ===")
            print(f"[OK] 1 Admin user: saijyothish04@gmail.com")
            print(f"[OK] 3 NGOs with verified profiles")
            print(f"[OK] 3 Volunteers with profiles")
            print(f"[OK] 3 Events with time slots")
            print(f"[OK] Sample bookings for testing")
            print(f"[OK] Admin roles and permissions")
            
            return True
            
        except Exception as e:
            print(f"[ERROR] Failed to populate data: {e}")
            db.session.rollback()
            return False

if __name__ == '__main__':
    success = populate_sample_data()
    if success:
        print("\n*** Database populated successfully! ***")
        print("You can now test the volunteer dashboard with:")
        print("Email: saijyothish21@gmail.com")
        print("Password: 1234567890")
    else:
        print("\n*** Failed to populate database ***")
