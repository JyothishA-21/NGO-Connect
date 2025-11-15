#!/usr/bin/env python3
"""
Debug volunteer dashboard issues
"""

from app import app, db, User, Volunteer, Booking, Event, NGO
from database.queries import init_queries

def debug_volunteer_dashboard():
    print("=== Debugging Volunteer Dashboard ===\n")
    
    with app.app_context():
        try:
            # Check all users and their roles
            print("1. All Users in Database:")
            users = User.query.all()
            for user in users:
                print(f"   - {user.first_name} {user.last_name} ({user.email}) - Role: {user.role}")
            
            # Check volunteer users specifically
            print("\n2. Users with 'volunteer' role:")
            volunteer_users = User.query.filter_by(role='volunteer').all()
            if not volunteer_users:
                print("   [ISSUE] No users with 'volunteer' role found!")
                return False
            
            for user in volunteer_users:
                print(f"   - {user.first_name} {user.last_name} ({user.email})")
                
                # Check if they have a volunteer profile
                volunteer_profile = Volunteer.query.filter_by(user_id=user.id).first()
                if volunteer_profile:
                    print(f"     [OK] Has volunteer profile (ID: {volunteer_profile.id})")
                else:
                    print(f"     [ERROR] Missing volunteer profile!")
            
            # Check if queries module works
            print("\n3. Testing Queries Module:")
            try:
                queries = init_queries(db, {
                    'User': User, 'NGO': NGO, 'Volunteer': Volunteer, 'Donor': None,
                    'Event': Event, 'TimeSlot': None, 'Booking': Booking, 'Message': None,
                    'Resource': None, 'Project': None
                })
                print("   [OK] Queries module initialized successfully")
                
                # Test volunteer stats for first volunteer
                if volunteer_users:
                    first_volunteer = Volunteer.query.filter_by(user_id=volunteer_users[0].id).first()
                    if first_volunteer:
                        stats = queries.get_volunteer_stats(first_volunteer.id)
                        print(f"   [OK] Volunteer stats: {stats}")
                        
                        recommended = queries.get_recommended_events(first_volunteer.id, 5)
                        print(f"   [OK] Recommended events: {len(recommended)} events")
                    else:
                        print("   [ERROR] No volunteer profile found for testing")
                        
            except Exception as e:
                print(f"   [ERROR] Queries module error: {e}")
                return False
            
            # Check volunteer dashboard template
            print("\n4. Checking Volunteer Template:")
            import os
            template_path = "templates/volunteer/dashboard.html"
            if os.path.exists(template_path):
                print(f"   [OK] Template exists: {template_path}")
            else:
                print(f"   [ERROR] Template missing: {template_path}")
                return False
            
            # Check database tables
            print("\n5. Database Tables:")
            tables = ['users', 'volunteers', 'bookings', 'events', 'ngos']
            for table in tables:
                try:
                    with db.engine.connect() as conn:
                        result = conn.execute(db.text(f"SELECT COUNT(*) FROM {table}"))
                        count = result.scalar()
                        print(f"   [OK] {table}: {count} records")
                except Exception as e:
                    print(f"   [ERROR] {table}: Error - {e}")
            
            return True
            
        except Exception as e:
            print(f"[ERROR] Debug failed: {e}")
            return False

if __name__ == '__main__':
    success = debug_volunteer_dashboard()
    if not success:
        print("\n*** Issues found that need to be fixed ***")
    else:
        print("\n*** Debug completed successfully ***")
