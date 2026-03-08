# Employee Payroll System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)

A **console-based Employee Payroll System** developed using **Python**.
The system manages employee records, calculates payroll automatically, applies tax and bonus rules, and generates salary reports and slips.

This project demonstrates the use of **Python functions, loops, conditions, dictionaries, and JSON file handling** in a **menu-driven console application**.

---

## Features

### Employee Management
* Add new employee records with validation
* View all employees in formatted table
* Search employee by ID or name
* Update employee information
* Delete employee records
* Employee count tracking

### Payroll Management
* Automatic salary calculation
* Overtime payment calculation (100/hour)
* Tax deduction using progressive brackets
* Bonus calculation based on salary range
* Net salary computation
* Complete salary breakdown display

### Reports & Analysis
* Payroll summary report for all employees
* Department-wise salary report with averages
* Highest paid employee detection
* Low salary alert with custom threshold
* Salary slip generation with file export

### Additional Features
* Persistent data storage using JSON
* Automatic data loading on startup
* Input validation (empty fields, working days ≤ 31)
* Update timestamps for audit trail
* Error handling throughout
* User-friendly interface with emojis

---

## Salary Calculation

```
Overtime Pay = Overtime Hours × 100
Gross Salary = Basic Salary + Overtime Pay
Tax = Based on salary brackets
Bonus = Based on salary range
Net Salary = Gross Salary + Bonus − Tax
```

### Tax Brackets
| Salary Range    | Tax Rate |
| --------------- | -------- |
| < 10,000        | 5%       |
| 10,000 – 20,000 | 10%      |
| > 20,000        | 15%      |

### Bonus Structure
| Salary Range    | Bonus |
| --------------- | ----- |
| < 10,000        | 500   |
| 10,000 – 20,000 | 1000  |
| > 20,000        | 2000  |

---

## Installation

### Requirements
- Python 3.6 or higher
- No external dependencies required

### 1. Clone the repository
```bash
git clone https://github.com/wubetlema/employee-payroll-system-python.git
```

### 2. Navigate to the project folder
```bash
cd employee-payroll-system-python
```

### 3. Run the program
```bash
python payroll_system.py
```

### 4. (Optional) Load sample data
```bash
python test_sample.py
```

---

## Sample Menu

```
==================================================
     EMPLOYEE PAYROLL SYSTEM
==================================================
1.  Add Employee
2.  View All Employees
3.  Search Employee
4.  Update Employee
5.  Delete Employee
6.  Calculate Payroll
7.  Payroll Summary
8.  Employee Count
9.  Generate Salary Slip
10. Department Wise Report
11. Highest Paid Employee
12. Low Salary Alert
13. Exit
==================================================
```

---

## Project Structure

```
employee-payroll-system-python/
│
├── payroll_system.py           # Main program
├── test_sample.py              # Sample data generator
├── payroll_data.json           # Employee data (auto-generated)
├── README.md                   # Documentation
├── QUICKSTART.md               # Quick start guide
├── REQUIREMENTS_CHECKLIST.md   # Requirements verification
├── IMPROVEMENTS.md             # Recent improvements
├── .gitignore                  # Git ignore rules
└── salary_slip_*.txt           # Generated salary slips
```

---

## Technologies Used

* **Python 3.x** - Core programming language
* **JSON** - Data persistence
* **Dictionaries** - Employee storage (O(1) lookups)
* **Lists & Tuples** - Tax and bonus brackets
* **Functions** - 20+ modular functions
* **Loops & Conditions** - Control flow
* **File I/O** - Data persistence
* **datetime** - Timestamps

---

## Code Features

### Data Structures
- Dictionary for employee storage (key: employee_id)
- Lists for tax and bonus brackets
- JSON for file persistence

### Functions (20+)
- `load_data()` - Load from file
- `save_data()` - Save to file
- `add_employee()` - Employee registration
- `calculate_payroll()` - Salary computation
- `calculate_tax()` - Tax calculation
- `calculate_bonus()` - Bonus calculation
- `view_all_employees()` - Display all records
- `search_employee()` - Search functionality
- `update_employee()` - Update records
- `delete_employee()` - Remove records
- `payroll_summary()` - Generate reports
- `generate_salary_slip()` - Create salary slip
- And more...

### Validation
- Employee ID uniqueness check
- Positive number validation
- Empty field prevention
- Working days ≤ 31 constraint
- Type validation (int/float)

---

## Usage Examples

### Adding an Employee
```
Enter Employee ID: 101
Enter Employee Name: John Doe
Enter Department: IT
Enter Position: Developer
Enter Basic Salary: 15000
Enter Working Days: 22
Enter Overtime Hours: 10

✓ Employee John Doe added successfully!
```

### Viewing Payroll Summary
```
ID         Name                 Gross        Tax        Bonus      Net         
--------------------------------------------------------------------------------
101        John Doe             16000.00     1600.00    1000.00    15400.00    
102        Jane Smith           12000.00     1200.00    1000.00    11800.00    
```

---

## Learning Objectives

This project demonstrates:
* Python programming fundamentals
* Menu-driven console applications
* Data structures (dictionaries, lists)
* File handling with JSON
* Modular programming using functions
* Input validation and error handling
* Control structures (loops, conditions)
* Professional code organization

---

## Recent Improvements

✅ **Empty field validation** - Prevents empty name/department/position  
✅ **Working days limit** - Maximum 31 days validation  
✅ **Update timestamps** - Tracks when records are modified  
✅ **Enhanced validation** - Better input validation throughout  
✅ **Audit trail** - Creation and update timestamps  

See [IMPROVEMENTS.md](IMPROVEMENTS.md) for details.

---

## Performance Features

- Efficient dictionary-based lookups (O(1) complexity)
- Minimal file I/O operations
- Clean, modular code structure
- Memory-efficient data storage
- Fast salary calculations

---

## Future Improvements

* Export payroll reports to CSV/Excel
* Email salary slips automatically
* Web-based interface using Flask/Django
* Database integration (SQLite/PostgreSQL)
* Multi-user login system with roles
* Attendance tracking integration
* Leave management system
* Performance rating module

---

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## Author

**Wubet Lema**  
Employee Payroll System Project – 2026

---

## License

This project is licensed under the **MIT License** - see the LICENSE file for details.

---

## Acknowledgments

* Python Software Foundation
* All contributors and testers
* Educational project for learning Python fundamentals

---

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

**⭐ Star this repository if you find it helpful!**
