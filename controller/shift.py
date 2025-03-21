from flask import jsonify, make_response
from flask_restful import Resource, request
from model.Shift import Shift, ShiftAssignment
from model.User import Users
from model.Department import Department
import datetime


def _serialize_shift(shift):
    data = shift.to_dict_resp()
    data['id'] = str(shift.id)
    return data


class ShiftResource(Resource):
    def get(self):
        items = Shift.objects(isDeleted=False).order_by('startTime')
        return make_response(jsonify({"status": "OK", "data": [_serialize_shift(i) for i in items]}))

    def post(self):
        body = request.get_json() or {}
        name = (body.get('name') or '').strip()
        code = (body.get('code') or '').strip().upper()
        if not name or not code or not body.get('startTime') or not body.get('endTime'):
            return make_response(jsonify({"status": "ERROR", "message": "name, code, startTime and endTime are required"}), 422)

        if Shift.objects(code=code, isDeleted=False).count() > 0:
            return make_response(jsonify({"status": "ERROR", "message": "Shift code already exists"}), 409)

        shift = Shift(
            name=name,
            code=code,
            startTime=body.get('startTime'),
            endTime=body.get('endTime'),
            graceMinutes=int(body.get('graceMinutes', 15)),
            breakMinutes=int(body.get('breakMinutes', 60)),
            isNightShift=bool(body.get('isNightShift', False))
        ).save()
        return make_response(jsonify({"status": "OK", "message": "Shift created", "data": _serialize_shift(shift)}), 201)

    def delete(self):
        body = request.get_json() or {}
        shift = Shift.objects(id=body.get('id'), isDeleted=False).first()
        if not shift:
            return make_response(jsonify({"status": "ERROR", "message": "Shift not found"}), 404)
        shift.isDeleted = True
        shift.isActive = False
        shift.save()
        return make_response(jsonify({"status": "OK", "message": "Shift deleted"}))


class ShiftAssignmentResource(Resource):
    def get(self):
        employee_id = request.args.get('employeeId')
        filters = {'isActive': True}
        if employee_id:
            filters['employee'] = employee_id
        items = ShiftAssignment.objects(**filters)
        data = []
        for item in items:
            row = item.to_dict_resp()
            row['id'] = str(item.id)
            row['employeeId'] = str(item.employee.id) if item.employee else None
            row['shiftId'] = str(item.shift.id) if item.shift else None
            row['shiftName'] = item.shift.name if item.shift else None
            data.append(row)
        return make_response(jsonify({"status": "OK", "data": data}))

    def post(self):
        body = request.get_json() or {}
        employee = Users.objects(id=body.get('employeeId')).first()
        shift = Shift.objects(id=body.get('shiftId'), isDeleted=False).first()
        if not employee or not shift:
            return make_response(jsonify({"status": "ERROR", "message": "Employee or shift not found"}), 404)

        effective_from = datetime.datetime.strptime(body.get('effectiveFrom'), '%Y-%m-%d').date()
        assignment = ShiftAssignment(
            employee=employee,
            shift=shift,
            effectiveFrom=effective_from,
            isActive=True
        )
        if body.get('departmentId'):
            dept = Department.objects(id=body.get('departmentId')).first()
            if dept:
                assignment.department = dept
        if body.get('effectiveTo'):
            assignment.effectiveTo = datetime.datetime.strptime(body.get('effectiveTo'), '%Y-%m-%d').date()
        assignment.save()

        row = assignment.to_dict_resp()
        row['id'] = str(assignment.id)
        return make_response(jsonify({"status": "OK", "message": "Shift assigned", "data": row}), 201)
