from models.company import Company
from src import db


class CompanyRepository:

    @staticmethod
    def save(company: Company) -> Company:
        db.session.add(company)
        db.session.commit()
        return company


    @staticmethod
    def find_by_id(id: int) -> Company or None:
        return Company.query.get(id)

    @staticmethod
    def find_all() -> list:
        return Company.query.all()

    @staticmethod
    def delete_by_id(id: int) -> bool:
        company = CompanyRepository.find_by_id(id)
        if company:
            db.session.delete(company)
            db.session.commit()
            return True
        return False