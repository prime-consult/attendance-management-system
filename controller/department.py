from flask import jsonify, make_response
from flask_restful import Resource, request
from model.Department import Department


class DepartmentResource(Resource):
    def get(self):
        items = Department.objects(isDeleted=False).order_by('name')
        data = [item.to_dict_resp() for item in items]
        for i, item in enumerate(items):
            data[i]['id'] = str(item.id)
        return make_response(jsonify({"status": "OK", "data": data}))

    def post(self):
        body = request.get_json() or {}
        name = (body.get('name') or '').strip()
        code = (body.get('code') or '').strip().upper()
        if not name or not code:
            return make_response(jsonify({"status": "ERROR", "message": "name and code are required"}), 422)

        if Department.objects(code=code, isDeleted=False).count() > 0:
            return make_response(jsonify({"status": "ERROR", "message": "Department code already exists"}), 409)

        dept = Department(
            name=name,
            code=code,
            description=body.get('description'),
            managerEmail=body.get('managerEmail'),
            isActive=body.get('isActive', True)
        ).save()
        payload = dept.to_dict_resp()
        payload['id'] = str(dept.id)
        return make_response(jsonify({"status": "OK", "message": "Department created", "data": payload}), 201)

    def put(self):
        body = request.get_json() or {}
        dept_id = body.get('id')
        if not dept_id:
            return make_response(jsonify({"status": "ERROR", "message": "id is required"}), 422)
        dept = Department.objects(id=dept_id, isDeleted=False).first()
        if not dept:
            return make_response(jsonify({"status": "ERROR", "message": "Department not found"}), 404)

        for field in ('name', 'code', 'description', 'managerEmail', 'isActive'):
            if field in body:
                setattr(dept, field, body[field])
        dept.save()
        payload = dept.to_dict_resp()
        payload['id'] = str(dept.id)
        return make_response(jsonify({"status": "OK", "message": "Department updated", "data": payload}))

    def delete(self):
        body = request.get_json() or {}
        dept_id = body.get('id')
        dept = Department.objects(id=dept_id, isDeleted=False).first()
        if not dept:
            return make_response(jsonify({"status": "ERROR", "message": "Department not found"}), 404)
        dept.isDeleted = True
        dept.isActive = False
        dept.save()
        return make_response(jsonify({"status": "OK", "message": "Department deleted"}))
