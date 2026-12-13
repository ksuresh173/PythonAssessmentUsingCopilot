from employee_management import Employee, EmployeeManager


def main() -> None:
    manager = EmployeeManager()

    employee = Employee(
        employee_id=101,
        name="Anil Kumar",
        email="anil@example.com",
        department="Engineering",
    )

    manager.add_employee(employee)

    print("Employee details:")
    print(manager.get_employee(101))

    manager.update_employee(
        employee_id=101,
        name="Anil Kumar",
        email="anil.kumar@example.com",
        department="Technology",
    )

    print("\nUpdated employee:")
    print(manager.get_employee(101))


if __name__ == "__main__":
    main()
