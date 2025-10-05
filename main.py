

def add_employee(employees):
    if len(employees) >= 8:
        print("Limit reached: Maximum 8 employees allowed.")
        return

    try:
        id_input = int(input("Enter ID (integer): ").strip())
    except ValueError:
        print("Invalid ID. Must be an integer.")
        return

    # check duplicate ID
    if any(emp["id"] == id_input for emp in employees):
        print(f"Employee with ID {id_input} already exists.")
        return

    name = input("Enter Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    department = input("Enter Department: ").strip()
    role = input("Enter Role: ").strip()

    try:
        salary_raw = input("Enter Salary (number): ").strip()
        salary = float(salary_raw) if "." in salary_raw else int(salary_raw)
    except ValueError:
        print("Invalid salary. Enter a numeric value.")
        return

    employee = {
        "id": id_input,
        "name": name,
        "department": department,
        "role": role,
        "salary": salary
    }
    employees.append(employee)
    print("Employee added successfully.")


def view_employees(employees):
    if not employees:
        print("No employees found.")
        return

    # Print table header
    print("-" * 72)
    print(f"{'ID':<6}{'Name':<20}{'Department':<16}{'Role':<16}{'Salary':>10}")
    print("-" * 72)
    for emp in employees:
        print(f"{emp['id']:<6}{emp['name']:<20}{emp['department']:<16}{emp['role']:<16}{str(emp['salary']):>10}")
    print("-" * 72)


def search_employee(employees):
    if not employees:
        print("No employees to search.")
        return

    query = input("Search by ID or Name: ").strip()
    if not query:
        print("Empty search query.")
        return

    found = []
    # try ID search
    try:
        q_id = int(query)
        found = [emp for emp in employees if emp["id"] == q_id]
    except ValueError:
        q_lower = query.lower()
        found = [emp for emp in employees if q_lower in emp["name"].lower()]

    if not found:
        print("Employee not found.")
    else:
        print(f"Found {len(found)} result(s):")
        for emp in found:
            print("-" * 40)
            print(f"ID        : {emp['id']}")
            print(f"Name      : {emp['name']}")
            print(f"Department: {emp['department']}")
            print(f"Role      : {emp['role']}")
            print(f"Salary    : {emp['salary']}")
        print("-" * 40)


def update_employee(employees):
    if not employees:
        print("No employees to update.")
        return

    try:
        id_input = int(input("Enter ID of employee to update: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    for emp in employees:
        if emp["id"] == id_input:
            print("Employee found:")
            print(f"1. Name      : {emp['name']}")
            print(f"2. Department: {emp['department']}")
            print(f"3. Role      : {emp['role']}")
            print(f"4. Salary    : {emp['salary']}")
            print("5. Update all fields")
            print("0. Cancel")
            choice = input("Choose field to update (number): ").strip()

            if choice == "0":
                print("Update cancelled.")
                return
            if choice == "1":
                new = input("Enter new Name: ").strip()
                if new:
                    emp["name"] = new
            elif choice == "2":
                new = input("Enter new Department: ").strip()
                if new:
                    emp["department"] = new
            elif choice == "3":
                new = input("Enter new Role: ").strip()
                if new:
                    emp["role"] = new
            elif choice == "4":
                try:
                    salary_raw = input("Enter new Salary: ").strip()
                    emp["salary"] = float(salary_raw) if "." in salary_raw else int(salary_raw)
                except ValueError:
                    print("Invalid salary. Update aborted for salary.")
                    return
            elif choice == "5":
                new_name = input("Enter new Name: ").strip()
                new_dept = input("Enter new Department: ").strip()
                new_role = input("Enter new Role: ").strip()
                try:
                    salary_raw = input("Enter new Salary: ").strip()
                    new_salary = float(salary_raw) if "." in salary_raw else int(salary_raw)
                except ValueError:
                    print("Invalid salary. Update aborted.")
                    return
                if new_name:
                    emp["name"] = new_name
                emp["department"] = new_dept
                emp["role"] = new_role
                emp["salary"] = new_salary
            else:
                print("Invalid choice.")
                return

            print("Employee updated successfully.")
            return

    print(f"No employee with ID {id_input} found.")


def delete_employee(employees):
    if not employees:
        print("No employees to delete.")
        return

    try:
        id_input = int(input("Enter ID of employee to delete: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    for i, emp in enumerate(employees):
        if emp["id"] == id_input:
            confirm = input(f"Are you sure you want to delete {emp['name']} (y/n)? ").strip().lower()
            if confirm == "y":
                employees.pop(i)
                print("Employee deleted successfully.")
            else:
                print("Deletion cancelled.")
            return

    print(f"No employee with ID {id_input} found.")


def menu():
    employees = []
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_employee(employees)
        elif choice == "2":
            view_employees(employees)
        elif choice == "3":
            search_employee(employees)
        elif choice == "4":
            update_employee(employees)
        elif choice == "5":
            delete_employee(employees)
        elif choice == "6":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number between 1 and 6.")


if __name__ == "__main__":
    menu()
