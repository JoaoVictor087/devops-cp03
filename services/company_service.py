from models.company import Company
from repositories.company_repository import CompanyRepository


class CompanyService:

    @staticmethod
    def create_company(data: dict) -> Company:
        new_company = Company(
            name=data.get('name'),
            cnpj=data.get('cnpj')
        )
        return CompanyRepository.save(new_company)

    @staticmethod
    def get_company_by_id(id: int) -> Company:
        company = CompanyRepository.find_by_id(id)
        if not company:
            raise ValueError(f"Empresa com ID {id} não foi encontrada.")
        return company

    @staticmethod
    def list_all_companies() -> list:
        return CompanyRepository.find_all()

    @staticmethod
    def delete_company(id: int) -> None:
        CompanyService.get_company_by_id(id)
        CompanyRepository.delete_by_id(id)