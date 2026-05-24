from models.employee import Employee
from repositories.company_repository import CompanyRepository
from repositories.employee_repository import EmployeeRepository
from services.company_service import CompanyService

class EmployeeService:

    @staticmethod
    def create_employee(data: dict) -> Employee:
        company_id = data.get('company_id')
        company = CompanyRepository.find_by_id(company_id)

        if not company:
            raise ValueError(f"Não é possível cadastrar o funcionário. A empresa com ID {company_id} não existe.")

        new_employee = Employee(
            name=data.get('name'),
            age=data.get('age'),
            role=data.get('role'),
            salary=data.get('salary'),
            company_id=company.id
        )
        return EmployeeRepository.save(new_employee)

    @staticmethod
    def get_employee_by_id(id: int) -> Employee:
        employee = EmployeeRepository.find_by_id(id)
        if not employee:
            raise ValueError(f"Funcionário com ID {id} não foi encontrado.")
        return employee

    @staticmethod
    def list_employees_by_company(company_id: int) -> list:
        CompanyService.get_company_by_id(company_id)

        return EmployeeRepository.find_by_company_id(company_id)

    @staticmethod
    def update_employee(id: int, data: dict) -> Employee:
        employee = EmployeeService.get_employee_by_id(id)

        employee.name = data.get('name', employee.name)
        employee.role = data.get('role', employee.role)
        employee.salary = data.get('salary', employee.salary)

        return EmployeeRepository.save(employee)

    @staticmethod
    def delete_employee(id: int) -> None:
        EmployeeService.get_employee_by_id(id)
        EmployeeRepository.delete_by_id(id)