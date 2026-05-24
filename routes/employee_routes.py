from flask import Blueprint, request, jsonify

from services.employee_service import EmployeeService

employee_bp = Blueprint('employee_routes', __name__)

@employee_bp.route('/employees', methods=['POST'])
def create():
    data = request.get_json()
    try:
        new_employee = EmployeeService.create_employee(data)
        return jsonify(new_employee.to_dict()), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@employee_bp.route('/companies/<int:company_id>/employees', methods=['GET'])
def list_by_company(company_id: int):
    try:
        employees = EmployeeService.list_employees_by_company(company_id)
        employees_dict = [emp.to_dict() for emp in employees]
        return jsonify(employees_dict), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404

@employee_bp.route('/employees/<int:id>', methods=['PUT'])
def update(id: int):
    data = request.get_json()
    try:
        updated_employee = EmployeeService.update_employee(id, data)
        return jsonify(updated_employee.to_dict()), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404

@employee_bp.route('/employees/<int:id>', methods=['DELETE'])
def delete(id: int):
    try:
        EmployeeService.delete_employee(id)
        return '', 204
    except ValueError as e:
        return jsonify({"error": str(e)}), 404