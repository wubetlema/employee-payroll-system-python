"""
Sample test script to demonstrate the payroll system functionality
This script creates sample employees and demonstrates calculations
"""

import json

# Sample employee data
sample_employees = {
    "101": {
        "id": "101",
        "name": "Abel Tesfaye",
        "department": "IT",
        "position": "Senior Developer",
        "basic_salary": 15000,
        "working_days": 22,
        "overtime_hours": 10,
        "created_date": "2026-03-08 10:00:00"
    },
    "102": {
        "id": "102",
        "name": "Sara Mohammed",
        "department": "HR",
        "position": "HR Manager",
        "basic_salary": 12000,
        "working_days": 22,
        "overtime_hours": 5,
        "created_date": "2026-03-08 10:05:00"
    },
    "103": {
        "id": "103",
        "name": "Daniel Kebede",
        "department": "Finance",
        "position": "Accountant",
        "basic_salary": 8000,
        "working_days": 22,
        "overtime_hours": 0,
        "created_date": "2026-03-08 10:10:00"
    },
    "104": {
        "id": "104",
        "name": "Meron Assefa",
        "department": "IT",
        "position": "Junior Developer",
        "basic_salary": 9000,
        "working_days": 22,
        "overtime_hours": 8,
        "created_date": "2026-03-08 10:15:00"
    },
    "105": {
        "id": "105",
        "name": "Yohannes Haile",
        "department": "Sales",
        "position": "Sales Manager",
        "basic_salary": 25000,
        "working_days": 22,
        "overtime_hours": 15,
        "created_date": "2026-03-08 10:20:00"
    }
}

def create_sample_data():
    """Create sample employee data file"""
    try:
        with open('payroll_data.json', 'w') as f:
            json.dump(sample_employees, f, indent=2)
        print("✓ Sample data created successfully!")
        print(f"✓ Created {len(sample_employees)} sample employees")
        print("\nSample Employees:")
        print("-" * 60)
        for emp in sample_employees.values():
            print(f"ID: {emp['id']:<5} Name: {emp['name']:<20} Dept: {emp['department']}")
        print("-" * 60)
        print("\nYou can now run: python payroll_system.py")
    except Exception as e:
        print(f"❌ Error creating sample data: {e}")

if __name__ == "__main__":
    print("="*60)
    print("  EMPLOYEE PAYROLL SYSTEM - SAMPLE DATA GENERATOR")
    print("="*60)
    print("\nThis will create sample employee data for testing.")
    
    choice = input("\nCreate sample data? (yes/no): ").strip().lower()
    
    if choice == 'yes':
        create_sample_data()
    else:
        print("Operation cancelled.")
