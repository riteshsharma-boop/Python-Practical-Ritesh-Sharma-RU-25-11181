# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 3
# Question Number: 3.2 - University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"[{self.emp_id}] {self.name} ({self.department}) - Net Salary: Rs. {self.calculate_salary():.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor

def main():
    employees = [
        FullTimeEmployee("E101", "Aarav Sharma", "CSE", 50000, 10000, 5000, 4000),
        PartTimeEmployee("E102", "Neha Verma", "Maths", 600, 45),
        Intern("E103", "Rohan Das", "IT", 15000, 0.92),
        FullTimeEmployee("E104", "Priya Nair", "ECE", 48000, 9600, 4800, 3000),
    ]

    print("--- Monthly University Payroll Report ---")
    total_expenditure = 0.0
    for emp in employees:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()

    print("-" * 50)
    print(f"Total Monthly Expenditure: Rs. {total_expenditure:.2f}")

if __name__ == "__main__":
    main()
