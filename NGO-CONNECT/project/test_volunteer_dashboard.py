#!/usr/bin/env python3
"""
Test volunteer dashboard functionality
"""

from app import app, db, User, Volunteer
from flask import url_for

def test_volunteer_dashboard():
    print("=== Testing Volunteer Dashboard ===\n")
    
    with app.app_context():
        try:
            # Test the volunteer dashboard route directly
            with app.test_client() as client:
                # Get a volunteer user
                volunteer_user = User.query.filter_by(email='saijyothish21@gmail.com').first()
                if not volunteer_user:
                    print("[ERROR] Test volunteer user not found")
                    return False
                
                print(f"1. Testing with volunteer: {volunteer_user.first_name} {volunteer_user.last_name}")
                
                # Login the volunteer user (simulate login)
                with client.session_transaction() as sess:
                    sess['_user_id'] = str(volunteer_user.id)
                    sess['_fresh'] = True
                
                # Test the volunteer dashboard route
                print("2. Testing /volunteer/dashboard route...")
                response = client.get('/volunteer/dashboard')
                
                print(f"   Response status: {response.status_code}")
                
                if response.status_code == 200:
                    print("   [OK] Volunteer dashboard loaded successfully!")
                    
                    # Check if the response contains expected content
                    response_data = response.get_data(as_text=True)
                    if 'volunteer' in response_data.lower() or 'dashboard' in response_data.lower():
                        print("   [OK] Dashboard content appears correct")
                    else:
                        print("   [WARN] Dashboard content may be incomplete")
                    
                    return True
                    
                elif response.status_code == 302:
                    print(f"   [REDIRECT] Redirected to: {response.location}")
                    return False
                    
                else:
                    print(f"   [ERROR] Unexpected status code: {response.status_code}")
                    return False
                    
        except Exception as e:
            print(f"[ERROR] Test failed: {e}")
            return False

if __name__ == '__main__':
    success = test_volunteer_dashboard()
    if success:
        print("\n*** Volunteer Dashboard is working! ***")
        print("You can now access it at: http://127.0.0.1:5000/volunteer/dashboard")
        print("Login with: saijyothish21@gmail.com / 1234567890")
    else:
        print("\n*** Volunteer Dashboard test failed ***")
