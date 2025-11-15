#!/usr/bin/env python3
"""
Setup admin permissions and roles in the database
"""

from app import app, db, User, AdminRole, AdminUserRole
from datetime import datetime

def setup_admin_permissions():
    print("=== Setting Up Admin Permissions ===\n")
    
    with app.app_context():
        try:
            # Define admin roles with permissions
            admin_roles = [
                {
                    'name': 'super_admin',
                    'description': 'Full administrative access to all system features',
                    'permissions': {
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
                    }
                },
                {
                    'name': 'user_manager',
                    'description': 'Manage user accounts and basic operations',
                    'permissions': {
                        'manage_users': True,
                        'create_users': True,
                        'view_audit_logs': True
                    }
                },
                {
                    'name': 'content_manager',
                    'description': 'Manage site content and moderate NGOs/events',
                    'permissions': {
                        'manage_ngos': True,
                        'manage_events': True,
                        'manage_content': True,
                        'view_audit_logs': True
                    }
                }
            ]
            
            print("1. Creating Admin Roles...")
            
            # Create or update admin roles
            import json
            
            for role_data in admin_roles:
                existing_role = AdminRole.query.filter_by(name=role_data['name']).first()
                
                if existing_role:
                    # Update existing role
                    existing_role.description = role_data['description']
                    existing_role.permissions = json.dumps(role_data['permissions'])
                    print(f"   [UPDATED] {role_data['name']}")
                else:
                    # Create new role
                    new_role = AdminRole(
                        name=role_data['name'],
                        description=role_data['description'],
                        permissions=json.dumps(role_data['permissions']),
                        created_at=datetime.utcnow()
                    )
                    db.session.add(new_role)
                    print(f"   [CREATED] {role_data['name']}")
            
            db.session.commit()
            
            print("\n2. Assigning Permissions to Admin Users...")
            
            # Get all admin users
            admin_users = User.query.filter_by(role='admin').all()
            
            for admin_user in admin_users:
                print(f"\n   Processing admin: {admin_user.first_name} {admin_user.last_name} ({admin_user.email})")
                
                # Assign super_admin role to all existing admin users
                super_admin_role = AdminRole.query.filter_by(name='super_admin').first()
                
                if super_admin_role:
                    # Check if user already has super_admin role
                    existing_assignment = AdminUserRole.query.filter_by(
                        user_id=admin_user.id,
                        role_id=super_admin_role.id
                    ).first()
                    
                    if not existing_assignment:
                        # Assign super_admin role
                        user_role = AdminUserRole(
                            user_id=admin_user.id,
                            role_id=super_admin_role.id,
                            assigned_at=datetime.utcnow(),
                            assigned_by=admin_user.id  # Self-assigned for initial setup
                        )
                        db.session.add(user_role)
                        print(f"     [ASSIGNED] super_admin role")
                    else:
                        print(f"     [EXISTS] super_admin role")
            
            db.session.commit()
            
            print("\n3. Verification...")
            
            # Verify setup
            total_roles = AdminRole.query.count()
            total_assignments = AdminUserRole.query.count()
            
            print(f"   [OK] Total admin roles: {total_roles}")
            print(f"   [OK] Total role assignments: {total_assignments}")
            
            # Show roles for each admin
            for admin_user in admin_users:
                user_roles = db.session.query(AdminRole).join(
                    AdminUserRole, AdminRole.id == AdminUserRole.role_id
                ).filter(AdminUserRole.user_id == admin_user.id).all()
                
                role_names = [role.name for role in user_roles]
                print(f"   [OK] {admin_user.email}: {role_names}")
            
            print("\n=== Admin Permissions Setup Complete! ===")
            print("All admin users now have full permissions to access all features.")
            
            return True
            
        except Exception as e:
            print(f"[ERROR] Setup failed: {e}")
            db.session.rollback()
            return False

if __name__ == '__main__':
    setup_admin_permissions()
