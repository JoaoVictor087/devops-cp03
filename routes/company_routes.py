from flask import Blueprint, request, jsonify

from services.company_service import CompanyService

company_bp = Blueprint('company_routes', __name__)

@company_bp.route('/companies', methods=['POST'])
def create():
    data = request.get_json()
    try:
        new_company = CompanyService.create_company(data)
        return jsonify(new_company.to_dict()), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@company_bp.route('/companies', methods=['GET'])
def list_all():
    companies = CompanyService.list_all_companies()
    companies_dict = [company.to_dict() for company in companies]
    return jsonify(companies_dict), 200

@company_bp.route('/companies/<int:id>', methods=['GET'])
def get_by_id(id: int):
    try:
        company = CompanyService.get_company_by_id(id)
        return jsonify(company.to_dict()), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404

@company_bp.route('/companies/<int:id>', methods=['DELETE'])
def delete(id: int):
    try:
        CompanyService.delete_company(id)
        return '', 204
    except ValueError as e:
        return jsonify({"error": str(e)}), 404