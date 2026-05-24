from models.employee import Employee
from src import db

class EmployeeRepository:

    @staticmethod
    def save(employee: Employee) -> Employee:
        db.session.add(employee)
        db.session.commit()
        return employee

    @staticmethod
    def find_by_id(id: int) -> Employee or None:
        return Employee.query.get(id)

    @staticmethod
    def find_by_company_id(company_id: int) -> list:
        return Employee.query.filter_by(company_id=company_id).all()

    @staticmethod
    def delete_by_id(id: int) -> bool:
        employee = EmployeeRepository.find_by_id(id)
        if employee:
            db.session.delete(employee)
            db.session.commit()
            return True
        return False