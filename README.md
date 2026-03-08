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

* Add new employee records
* View all employees in formatted table
* Search employee by ID or name
* Update employee information
* Delete employee records

### Payroll Management

* Automatic salary calculation
* Overtime payment calculation
* Tax deduction using salary brackets
* Bonus calculation based on salary range
* Net salary computation

### Reports & Analysis

* Payroll summary report
* Department-wise salary report
* Highest paid employee detection
* Low salary alert

### Additional Features

* Persistent data storage using JSON
* Automatic data loading on startup
* Salary slip generation
* Input validation and error handling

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

### 1. Clone the repository

git clone https://github.com/yourusername/employee-payroll-system-python.git

### 2. Navigate to the project folder

cd employee-payroll-system-python

### 3. Run the program

python payroll_system.py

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
employee-payroll-system-python
│
├── payroll_system.py
├── sample_data_generator.py
├── payroll_data.json
├── README.md
├── LICENSE
└── .gitignore
```

---

## Technologies Used

* Python
* JSON File Storage
* File Handling
* Console Interface

---

## Learning Objectives

This project demonstrates:

* Python programming fundamentals
* Menu-driven console applications
* Data structures (dictionaries)
* File handling with JSON
* Modular programming using functions

---

## Future Improvements

* Export payroll reports to Excel
* Email salary slips
* Web-based interface
* Database integration
* Multi-user login system

---

## Author

Wubet
Employee Payroll System Project – 2026

---

## License

This project is licensed under the **MIT License**.
