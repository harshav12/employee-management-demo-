from database import get_employees
from utils.salary import calculate_annual_salary


class EmployeeService:

    def list_employees(self):
        return get_employees()

    def get_employee_salary(self, employee_id):

        for employee in get_employees():

            if employee["id"] == employee_id:
                return calculate_annual_salary(
                    employee["salary"]
                )

        return None