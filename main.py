from services.employee import EmployeeService


def main():

    service = EmployeeService()

    print(service.list_employees())
    print(service.get_employee_salary(1))


if __name__ == "__main__":
    main()