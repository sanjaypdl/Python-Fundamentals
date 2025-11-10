import json

class Employee:
    def __init__(self, name, age, position, salary, department, location):
        # Private attributes (has two underscore)
        self.__name = name
        self.__age = age
        self.__position = position
        self.__salary = salary
        # Public attributes(no underscore)
        self.department = department
        self.location = location

    def to_dict(self):
        #Convert employee to dictionary for JSON storage
        return {
            "name": self.__name,
            "age": self.__age,
            "position": self.__position,
            "salary": self.__salary,
            "department": self.department,
            "location": self.location
        }
    #staticmethod
    #related to class but not dependent on it.
    @staticmethod
    def load_data(filename="Current_Employees.json"):
        #Loading employees from json file
        try:
            with open(filename, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    @staticmethod
    def save_data(data, filename="Current_Employees.json"):
        #Saving employees to json file
        try:
            with open(filename, "w") as file:
                json.dump(data, file, indent=2)
        except Exception as e:
            print("Error saving file:", e)

    @staticmethod
    def initialize_data(filename="Current_Employees.json"):
        #Initializing with 4 employees as per requirement
        employees = Employee.load_data(filename)
        if employees:
            return
        default_employees = [
            Employee("Raj", 30, "Manager", 80000.0, "HR", "Perth").to_dict(),
            Employee("Hari", 28, "Engineer", 75000.0, "IT", "Sydney").to_dict(),
            Employee("Sagar", 35, "Analyst", 70000.0, "Finance", "Melbourne").to_dict(),
            Employee("Manish", 25, "Technician", 60000.0, "Support", "Adelaide").to_dict()
        ]
        Employee.save_data(default_employees, filename)
        print("4 default employees created successfully.\n")

    @staticmethod
    def add_employee():
        #Adding new employee
        employees = Employee.load_data()
        try:
            name = input("Enter Name: ").strip()
            if not name:
                print("Name cannot be empty.")
                return

            position = input("Enter Position: ").strip()
            if not position:
                print("Position cannot be empty.")
                return

            try:
                age = int(input("Enter Age (integer): ").strip())
            except ValueError:
                print("Invalid Age! Must be an integer.")
                return

            try:
                salary = float(input("Enter Salary (float): ").strip())
            except ValueError:
                print("Invalid Salary! Must be a number.")
                return

            department = input("Enter Department: ").strip() or "General"
            location = input("Enter Location: ").strip() or "Unknown"

            for emp in employees:
                if emp["name"].lower() == name.lower() or emp["position"].lower() == position.lower():
                    print("Duplicate employee name or position found. Cannot add.")
                    return

            new_emp = Employee(name, age, position, salary, department, location).to_dict()
            employees.append(new_emp)
            Employee.save_data(employees)
            print("Employee added successfully.\n")
        except Exception as e:
            print("Unexpected error while adding employee:", e)

    @staticmethod
    def view_all():
        #Displaying all employees
        employees = Employee.load_data()
        if not employees:
            print("No employee records found.\n")
            return
        print("\n----- Current Employees -----")
        for emp in employees:
            print(emp)
        print("-----------------------------\n")

    @staticmethod
    def update_employee():
        #Updating employee details
        employees = Employee.load_data()
        if not employees:
            print("No employees found to update.\n")
            return

        name = input("Enter the name of employee to update: ").strip()
        for emp in employees:
            if emp["name"].lower() == name.lower():
                try:
                    try:
                        new_age = int(input(f"New Age (current {emp['age']}): ").strip())
                    except ValueError:
                        print("Invalid input. Age must be an integer.")
                        return

                    try:
                        new_salary = float(input(f"New Salary (current {emp['salary']}): ").strip())
                    except ValueError:
                        print("Invalid input. Salary must be a number.")
                        return

                    emp["age"] = new_age
                    emp["position"] = input(f"New Position (current {emp['position']}): ").strip() or emp["position"]
                    emp["salary"] = new_salary
                    emp["department"] = input(f"New Department (current {emp['department']}): ").strip() or emp["department"]
                    emp["location"] = input(f"New Location (current {emp['location']}): ").strip() or emp["location"]

                    Employee.save_data(employees)
                    print("Employee updated successfully.\n")
                    return
                except Exception as e:
                    print("Error updating employee:", e)
                    return
        print("Employee not found.\n")

    @staticmethod
    def delete_employee():
        #Deleting employee by name
        employees = Employee.load_data()
        if not employees:
            print("No employees to delete.\n")
            return

        name = input("Enter employee name to delete: ").strip()
        for emp in employees:
            if emp["name"].lower() == name.lower():
                employees.remove(emp)
                Employee.save_data(employees)
                print("Employee deleted successfully.\n")
                return
        print("Employee not found.\n")

    @staticmethod
    def search_employee():
        #Searching for employee by name
        employees = Employee.load_data()
        if not employees:
            print("No employees found.\n")
            return

        name = input("Enter employee name to search: ").strip()
        for emp in employees:
            if emp["name"].lower() == name.lower():
                print("Employee found:", emp, "\n")
                return
        print("Employee not found.\n")

    @staticmethod
    def sort_employees():
        #Sorting employees according to position and salary
        employees = Employee.load_data()
        if not employees:
            print("No employees to sort.\n")
            return

        print("1. Sort by Salary\n2. Sort by Position")
        choice = input("Enter choice: ").strip()

        def get_salary(emp):
            return float(emp["salary"])

        def get_position(emp):
            return emp["position"].lower()

        if choice == "1":
            employees.sort(key=get_salary)
            print("\nSorted by Salary:")
        elif choice == "2":
            employees.sort(key=get_position)
            print("\nSorted by Position:")
        else:
            print("Invalid choice.\n")
            return

        for emp in employees:
            print(emp)
        print()
#start of main function. The program starts from this point.
def main():
    Employee.initialize_data()
    #keeps program running until exited
    while True:
        print("Employee Management System")
        print("1. View All Employees")
        print("2. Add Employee")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Sort Employees")
        print("7. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            Employee.view_all()
        elif choice == "2":
            Employee.add_employee()
        elif choice == "3":
            Employee.update_employee()
        elif choice == "4":
            Employee.delete_employee()
        elif choice == "5":
            Employee.search_employee()
        elif choice == "6":
            Employee.sort_employees()
        elif choice == "7":
            print("Program Exited.\n")
            break
        else:
            print("Invalid option. Try again.\n")

main()
