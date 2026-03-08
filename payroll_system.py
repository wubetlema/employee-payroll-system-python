"""
Employee Payroll System
A console-based menu-driven Python program for managing employee payroll
"""

import json
import os
from datetime import datetime

# Constants
DATA_FILE = "payroll_data.json"
OVERTIME_RATE = 100
TAX_BRACKETS = [(10000, 0.05), (20000, 0.10), (float('inf'), 0.15)]
BONUS_BRACKETS = [(10000, 500), (20000, 1000), (float('inf'), 2000)]

# Global employee storage
employees = {}


def load_data():
    """Load employee data from file"""
    global employees
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                employees = json.load(f)
            print(f"✓ Loaded {len(employees)} employee records")
        except:
            employees = {}
            print("⚠ Starting with empty database")
    else:
        employees = {}


def save_data():
    """Save employee data to file"""
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(employees, f, indent=2)
        return True
    except:
        return False


def validate_positive_number(prompt, data_type=float, max_value=None):
    """Validate positive numeric input with optional max value"""
    while True:
        try:
            value = data_type(input(prompt))
            if value < 0:
                print("❌ Value must be positive")
                continue
            if max_value and value > max_value:
                print(f"❌ Value must be ≤ {max_value}")
                continue
            return value
        except ValueError:
            print("❌ Invalid input. Please enter a valid number")


def validate_non_empty_string(prompt):
    """Validate non-empty string input"""
    while True:
        value = input(prompt).strip()
        if not value:
            print("❌ This field cannot be empty")
            continue
        return value


def calculate_overtime_pay(overtime_hours):
    """Calculate overtime payment"""
    return overtime_hours * OVERTIME_RATE


def calculate_tax(gross_salary):
    """Calculate tax based on salary brackets"""
    for threshold, rate in TAX_BRACKETS:
        if gross_salary < threshold:
            return gross_salary * rate
    return 0


def calculate_bonus(gross_salary):
    """Calculate bonus based on salary brackets"""
    for threshold, bonus in BONUS_BRACKETS:
        if gross_salary < threshold:
            return bonus
    return 0


def calculate_payroll(employee):
    """Calculate complete payroll for an employee"""
    basic_salary = employee['basic_salary']
    overtime_hours = employee.get('overtime_hours', 0)
    
    overtime_pay = calculate_overtime_pay(overtime_hours)
    gross_salary = basic_salary + overtime_pay
    tax = calculate_tax(gross_salary)
    bonus = calculate_bonus(gross_salary)
    net_salary = gross_salary + bonus - tax
    
    return {
        'basic_salary': basic_salary,
        'overtime_pay': overtime_pay,
        'gross_salary': gross_salary,
        'tax': tax,
        'bonus': bonus,
        'net_salary': net_salary
    }


def add_employee():
    """Add new employee to the system"""
    print("\n" + "="*50)
    print("ADD NEW EMPLOYEE")
    print("="*50)
    
    while True:
        emp_id = input("Enter Employee ID: ").strip()
        if not emp_id:
            print("❌ Employee ID cannot be empty")
            continue
        if emp_id in employees:
            print("❌ Employee ID already exists")
            continue
        break
    
    name = validate_non_empty_string("Enter Employee Name: ")
    department = validate_non_empty_string("Enter Department: ")
    position = validate_non_empty_string("Enter Position: ")
    basic_salary = validate_positive_number("Enter Basic Salary: ")
    working_days = validate_positive_number("Enter Working Days: ", int, max_value=31)
    overtime_hours = validate_positive_number("Enter Overtime Hours: ")
    
    employees[emp_id] = {
        'id': emp_id,
        'name': name,
        'department': department,
        'position': position,
        'basic_salary': basic_salary,
        'working_days': working_days,
        'overtime_hours': overtime_hours,
        'created_date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    if save_data():
        print(f"\n✓ Employee {name} added successfully!")
    else:
        print("\n⚠ Employee added but failed to save to file")


def view_all_employees():
    """Display all employees in formatted table"""
    print("\n" + "="*80)
    print("ALL EMPLOYEES")
    print("="*80)
    
    if not employees:
        print("No employees found in the system")
        return
    
    print(f"{'ID':<10} {'Name':<20} {'Department':<15} {'Position':<15} {'Salary':<10}")
    print("-"*80)
    
    for emp in employees.values():
        print(f"{emp['id']:<10} {emp['name']:<20} {emp['department']:<15} "
              f"{emp['position']:<15} {emp['basic_salary']:<10.2f}")
    
    print(f"\nTotal Employees: {len(employees)}")


def search_employee():
    """Search employee by ID or Name"""
    print("\n" + "="*50)
    print("SEARCH EMPLOYEE")
    print("="*50)
    print("1. Search by ID")
    print("2. Search by Name")
    
    choice = input("Enter choice: ").strip()
    
    if choice == '1':
        emp_id = input("Enter Employee ID: ").strip()
        if emp_id in employees:
            display_employee_details(employees[emp_id])
        else:
            print("❌ Employee not found")
    
    elif choice == '2':
        name = input("Enter Employee Name: ").strip().lower()
        found = False
        for emp in employees.values():
            if name in emp['name'].lower():
                display_employee_details(emp)
                found = True
        if not found:
            print("❌ No employee found with that name")
    else:
        print("❌ Invalid choice")


def display_employee_details(employee):
    """Display detailed employee information with salary breakdown"""
    print("\n" + "-"*50)
    print("EMPLOYEE DETAILS")
    print("-"*50)
    print(f"ID:              {employee['id']}")
    print(f"Name:            {employee['name']}")
    print(f"Department:      {employee['department']}")
    print(f"Position:        {employee['position']}")
    print(f"Working Days:    {employee['working_days']}")
    print(f"Overtime Hours:  {employee.get('overtime_hours', 0)}")
    print(f"Created:         {employee.get('created_date', 'N/A')}")
    if 'last_updated' in employee:
        print(f"Last Updated:    {employee['last_updated']}")
    
    payroll = calculate_payroll(employee)
    print("\n--- SALARY BREAKDOWN ---")
    print(f"Basic Salary:    {payroll['basic_salary']:.2f}")
    print(f"Overtime Pay:    {payroll['overtime_pay']:.2f}")
    print(f"Gross Salary:    {payroll['gross_salary']:.2f}")
    print(f"Tax:             {payroll['tax']:.2f}")
    print(f"Bonus:           {payroll['bonus']:.2f}")
    print(f"Net Salary:      {payroll['net_salary']:.2f}")
    print("-"*50)


def update_employee():
    """Update employee information"""
    print("\n" + "="*50)
    print("UPDATE EMPLOYEE")
    print("="*50)
    
    emp_id = input("Enter Employee ID: ").strip()
    
    if emp_id not in employees:
        print("❌ Employee not found")
        return
    
    emp = employees[emp_id]
    
    while True:
        print(f"\nUpdating: {emp['name']}")
        print("1. Update Name")
        print("2. Update Department")
        print("3. Update Position")
        print("4. Update Salary")
        print("5. Update Working Days")
        print("6. Update Overtime Hours")
        print("7. Back to Main Menu")
        
        choice = input("Enter choice: ").strip()
        
        if choice == '1':
            emp['name'] = validate_non_empty_string("Enter new name: ")
            emp['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print("✓ Name updated")
        elif choice == '2':
            emp['department'] = validate_non_empty_string("Enter new department: ")
            emp['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print("✓ Department updated")
        elif choice == '3':
            emp['position'] = validate_non_empty_string("Enter new position: ")
            emp['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print("✓ Position updated")
        elif choice == '4':
            emp['basic_salary'] = validate_positive_number("Enter new salary: ")
            emp['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print("✓ Salary updated")
        elif choice == '5':
            emp['working_days'] = validate_positive_number("Enter new working days: ", int, max_value=31)
            emp['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print("✓ Working days updated")
        elif choice == '6':
            emp['overtime_hours'] = validate_positive_number("Enter new overtime hours: ")
            emp['last_updated'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print("✓ Overtime hours updated")
        elif choice == '7':
            break
        else:
            print("❌ Invalid choice")
        
        save_data()


def delete_employee():
    """Delete employee from system"""
    print("\n" + "="*50)
    print("DELETE EMPLOYEE")
    print("="*50)
    
    emp_id = input("Enter Employee ID to delete: ").strip()
    
    if emp_id not in employees:
        print("❌ Employee not found")
        return
    
    emp_name = employees[emp_id]['name']
    confirm = input(f"Are you sure you want to delete {emp_name}? (yes/no): ").strip().lower()
    
    if confirm == 'yes':
        del employees[emp_id]
        save_data()
        print(f"✓ Employee {emp_name} deleted successfully")
    else:
        print("❌ Deletion cancelled")


def calculate_single_payroll():
    """Calculate and display payroll for a single employee"""
    print("\n" + "="*50)
    print("CALCULATE PAYROLL")
    print("="*50)
    
    emp_id = input("Enter Employee ID: ").strip()
    
    if emp_id not in employees:
        print("❌ Employee not found")
        return
    
    display_employee_details(employees[emp_id])


def payroll_summary():
    """Display payroll summary for all employees"""
    print("\n" + "="*80)
    print("PAYROLL SUMMARY REPORT")
    print("="*80)
    
    if not employees:
        print("No employees found in the system")
        return
    
    print(f"{'ID':<10} {'Name':<20} {'Gross':<12} {'Tax':<10} {'Bonus':<10} {'Net':<12}")
    print("-"*80)
    
    total_gross = 0
    total_tax = 0
    total_bonus = 0
    total_net = 0
    
    for emp in employees.values():
        payroll = calculate_payroll(emp)
        print(f"{emp['id']:<10} {emp['name']:<20} {payroll['gross_salary']:<12.2f} "
              f"{payroll['tax']:<10.2f} {payroll['bonus']:<10.2f} {payroll['net_salary']:<12.2f}")
        
        total_gross += payroll['gross_salary']
        total_tax += payroll['tax']
        total_bonus += payroll['bonus']
        total_net += payroll['net_salary']
    
    print("-"*80)
    print(f"{'TOTAL':<30} {total_gross:<12.2f} {total_tax:<10.2f} {total_bonus:<10.2f} {total_net:<12.2f}")
    print(f"\nTotal Employees: {len(employees)}")


def department_wise_report():
    """Display salary report grouped by department"""
    print("\n" + "="*50)
    print("DEPARTMENT WISE SALARY REPORT")
    print("="*50)
    
    if not employees:
        print("No employees found")
        return
    
    dept_data = {}
    
    for emp in employees.values():
        dept = emp['department']
        payroll = calculate_payroll(emp)
        
        if dept not in dept_data:
            dept_data[dept] = {'count': 0, 'total_salary': 0}
        
        dept_data[dept]['count'] += 1
        dept_data[dept]['total_salary'] += payroll['net_salary']
    
    print(f"{'Department':<20} {'Employees':<15} {'Total Salary':<15} {'Avg Salary':<15}")
    print("-"*65)
    
    for dept, data in sorted(dept_data.items()):
        avg_salary = data['total_salary'] / data['count']
        print(f"{dept:<20} {data['count']:<15} {data['total_salary']:<15.2f} {avg_salary:<15.2f}")


def highest_paid_employee():
    """Find and display highest paid employee"""
    print("\n" + "="*50)
    print("HIGHEST PAID EMPLOYEE")
    print("="*50)
    
    if not employees:
        print("No employees found")
        return
    
    max_salary = 0
    top_employee = None
    
    for emp in employees.values():
        payroll = calculate_payroll(emp)
        if payroll['net_salary'] > max_salary:
            max_salary = payroll['net_salary']
            top_employee = emp
    
    if top_employee:
        display_employee_details(top_employee)


def low_salary_alert():
    """Display employees with salary below threshold"""
    print("\n" + "="*50)
    print("LOW SALARY ALERT")
    print("="*50)
    
    threshold = validate_positive_number("Enter salary threshold: ")
    
    low_salary_emps = []
    for emp in employees.values():
        payroll = calculate_payroll(emp)
        if payroll['net_salary'] < threshold:
            low_salary_emps.append((emp, payroll['net_salary']))
    
    if not low_salary_emps:
        print(f"✓ No employees found with salary below {threshold}")
        return
    
    print(f"\n{'ID':<10} {'Name':<20} {'Department':<15} {'Net Salary':<12}")
    print("-"*60)
    
    for emp, salary in low_salary_emps:
        print(f"{emp['id']:<10} {emp['name']:<20} {emp['department']:<15} {salary:<12.2f}")
    
    print(f"\nTotal: {len(low_salary_emps)} employees")


def generate_salary_slip():
    """Generate detailed salary slip for an employee"""
    print("\n" + "="*50)
    print("GENERATE SALARY SLIP")
    print("="*50)
    
    emp_id = input("Enter Employee ID: ").strip()
    
    if emp_id not in employees:
        print("❌ Employee not found")
        return
    
    emp = employees[emp_id]
    payroll = calculate_payroll(emp)
    
    slip = f"""
{'='*60}
                    SALARY SLIP
{'='*60}
Date: {datetime.now().strftime("%Y-%m-%d")}

Employee ID:        {emp['id']}
Employee Name:      {emp['name']}
Department:         {emp['department']}
Position:           {emp['position']}
Working Days:       {emp['working_days']}

{'='*60}
EARNINGS
{'='*60}
Basic Salary:                           {payroll['basic_salary']:>12.2f}
Overtime Pay ({emp.get('overtime_hours', 0)} hrs):              {payroll['overtime_pay']:>12.2f}
Bonus:                                  {payroll['bonus']:>12.2f}
                                        {'─'*15}
Gross Salary:                           {payroll['gross_salary']:>12.2f}

{'='*60}
DEDUCTIONS
{'='*60}
Tax:                                    {payroll['tax']:>12.2f}
                                        {'─'*15}
Total Deductions:                       {payroll['tax']:>12.2f}

{'='*60}
NET SALARY:                             {payroll['net_salary']:>12.2f}
{'='*60}

This is a computer-generated salary slip.
"""
    
    print(slip)
    
    save_choice = input("\nSave to file? (yes/no): ").strip().lower()
    if save_choice == 'yes':
        filename = f"salary_slip_{emp_id}_{datetime.now().strftime('%Y%m%d')}.txt"
        try:
            with open(filename, 'w') as f:
                f.write(slip)
            print(f"✓ Salary slip saved to {filename}")
        except:
            print("❌ Failed to save salary slip")


def employee_count():
    """Display total employee count"""
    print("\n" + "="*50)
    print(f"Total Employees in System: {len(employees)}")
    print("="*50)


def main_menu():
    """Display main menu and handle user choices"""
    while True:
        print("\n" + "="*50)
        print("     EMPLOYEE PAYROLL SYSTEM")
        print("="*50)
        print("1.  Add Employee")
        print("2.  View All Employees")
        print("3.  Search Employee")
        print("4.  Update Employee")
        print("5.  Delete Employee")
        print("6.  Calculate Payroll")
        print("7.  Payroll Summary")
        print("8.  Employee Count")
        print("9.  Generate Salary Slip")
        print("10. Department Wise Report")
        print("11. Highest Paid Employee")
        print("12. Low Salary Alert")
        print("13. Exit")
        print("="*50)
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            add_employee()
        elif choice == '2':
            view_all_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            update_employee()
        elif choice == '5':
            delete_employee()
        elif choice == '6':
            calculate_single_payroll()
        elif choice == '7':
            payroll_summary()
        elif choice == '8':
            employee_count()
        elif choice == '9':
            generate_salary_slip()
        elif choice == '10':
            department_wise_report()
        elif choice == '11':
            highest_paid_employee()
        elif choice == '12':
            low_salary_alert()
        elif choice == '13':
            print("\n" + "="*50)
            print("Thank you for using Employee Payroll System!")
            print("="*50)
            break
        else:
            print("❌ Invalid choice. Please try again.")
        
        input("\nPress Enter to continue...")


def main():
    """Main program entry point"""
    print("\n" + "="*50)
    print("  WELCOME TO EMPLOYEE PAYROLL SYSTEM")
    print("="*50)
    
    load_data()
    main_menu()


if __name__ == "__main__":
    main()
