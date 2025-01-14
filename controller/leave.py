import datetime
from flask import jsonify, make_response
from flask_restful import Resource, request
from model.Leave import LeaveRequest, LeaveBalance
from model.User import Users


def _serialize_leave(item):
    data = item.to_dict_resp()
    data['id'] = str(item.id)
    if item.employee:
        data['employeeId'] = str(item.employee.id)
        data['employeeEmail'] = getattr(item.employee, 'email', None)
    return data


class LeaveResource(Resource):
    def get(self):
        args = request.args
        filters = {'isDeleted': False}
        if args.get('employeeId'):
            filters['employee'] = args.get('employeeId')
        if args.get('status'):
            filters['status'] = args.get('status')
        items = LeaveRequest.objects(**filters).order_by('-createdAt')
        return make_response(jsonify({"status": "OK", "data": [_serialize_leave(i) for i in items]}))

    def post(self):
        body = request.get_json() or {}
        employee = Users.objects(id=body.get('employeeId'), isDeleted=False).first()
        if not employee:
            return make_response(jsonify({"status": "ERROR", "message": "Employee not found"}), 404)

        start = datetime.datetime.strptime(body.get('startDate'), '%Y-%m-%d').date()
        end = datetime.datetime.strptime(body.get('endDate'), '%Y-%m-%d').date()
        days = float(body.get('days') or ((end - start).days + 1))
        leave = LeaveRequest(
            employee=employee,
            leaveType=body.get('leaveType', 'ANNUAL'),
            startDate=start,
            endDate=end,
            days=days,
            reason=body.get('reason'),
            status='PENDING'
        ).save()
        return make_response(jsonify({
            "status": "OK",
            "message": "Leave request submitted",
            "data": _serialize_leave(leave)
        }), 201)

    def put(self):
        body = request.get_json() or {}
        leave = LeaveRequest.objects(id=body.get('id'), isDeleted=False).first()
        if not leave:
            return make_response(jsonify({"status": "ERROR", "message": "Leave request not found"}), 404)

        status = (body.get('status') or '').upper()
        if status not in ('APPROVED', 'REJECTED', 'CANCELLED'):
            return make_response(jsonify({"status": "ERROR", "message": "Invalid status"}), 422)

        leave.status = status
        leave.reviewNotes = body.get('reviewNotes')
        leave.reviewedAt = datetime.datetime.utcnow()
        reviewer_id = body.get('reviewedBy')
        if reviewer_id:
            reviewer = Users.objects(id=reviewer_id).first()
            if reviewer:
                leave.reviewedBy = reviewer
        leave.save()

        if status == 'APPROVED':
            year = leave.startDate.year
            balance = LeaveBalance.objects(employee=leave.employee, year=year).first()
            if not balance:
                balance = LeaveBalance(employee=leave.employee, year=year)
            mapping = {
                'ANNUAL': 'usedAnnual',
                'SICK': 'usedSick',
                'CASUAL': 'usedCasual'
            }
            field = mapping.get(leave.leaveType)
            if field:
                setattr(balance, field, getattr(balance, field, 0) + leave.days)
                balance.save()

        return make_response(jsonify({
            "status": "OK",
            "message": f"Leave {status.lower()}",
            "data": _serialize_leave(leave)
        }))


class LeaveBalanceResource(Resource):
    def get(self):
        employee_id = request.args.get('employeeId')
        year = int(request.args.get('year') or datetime.date.today().year)
        if not employee_id:
            return make_response(jsonify({"status": "ERROR", "message": "employeeId is required"}), 422)
        employee = Users.objects(id=employee_id).first()
        if not employee:
            return make_response(jsonify({"status": "ERROR", "message": "Employee not found"}), 404)

        balance = LeaveBalance.objects(employee=employee, year=year).first()
        if not balance:
            balance = LeaveBalance(employee=employee, year=year).save()

        data = balance.to_dict_resp()
        data['id'] = str(balance.id)
        data['remainingAnnual'] = balance.annual - balance.usedAnnual
        data['remainingSick'] = balance.sick - balance.usedSick
        data['remainingCasual'] = balance.casual - balance.usedCasual
        return make_response(jsonify({"status": "OK", "data": data}))
