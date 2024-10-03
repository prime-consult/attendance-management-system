import datetime
from flask import jsonify, make_response
from flask_restful import Resource, request
from model.Attendance import Attendance
from model.User import Users


def _serialize(record):
    data = record.to_dict_resp()
    data['id'] = str(record.id)
    if record.employee:
        data['employeeId'] = str(record.employee.id)
        data['employeeEmail'] = getattr(record.employee, 'email', None)
        data['employeeName'] = ' '.join(filter(None, [
            getattr(record.employee, 'firstName', None),
            getattr(record.employee, 'lastName', None)
        ])) or getattr(record.employee, 'email', '')
    return data


class AttendanceResource(Resource):
    def get(self):
        args = request.args
        filters = {'isDeleted': False}
        if args.get('employeeId'):
            filters['employee'] = args.get('employeeId')
        if args.get('status'):
            filters['status'] = args.get('status')
        if args.get('fromDate') and args.get('toDate'):
            filters['workDate__gte'] = datetime.datetime.strptime(args.get('fromDate'), '%Y-%m-%d').date()
            filters['workDate__lte'] = datetime.datetime.strptime(args.get('toDate'), '%Y-%m-%d').date()

        records = Attendance.objects(**filters).order_by('-workDate')
        return make_response(jsonify({
            "status": "OK",
            "data": [_serialize(r) for r in records]
        }))

    def post(self):
        body = request.get_json() or {}
        employee_id = body.get('employeeId')
        action = (body.get('action') or 'CHECK_IN').upper()
        work_date = body.get('workDate')
        if work_date:
            work_date = datetime.datetime.strptime(work_date, '%Y-%m-%d').date()
        else:
            work_date = datetime.date.today()

        employee = Users.objects(id=employee_id, isDeleted=False).first()
        if not employee:
            return make_response(jsonify({"status": "ERROR", "message": "Employee not found"}), 404)

        record = Attendance.objects(employee=employee, workDate=work_date, isDeleted=False).first()
        now = datetime.datetime.utcnow()

        if action == 'CHECK_IN':
            if record and record.checkIn:
                return make_response(jsonify({"status": "ERROR", "message": "Already checked in"}), 409)
            if not record:
                record = Attendance(employee=employee, workDate=work_date)
            record.checkIn = now
            record.status = body.get('status', 'PRESENT')
            record.workMode = body.get('workMode', 'OFFICE')
            record.location = body.get('location')
            record.faceVerified = bool(body.get('faceVerified', False))
            record.notes = body.get('notes')
            record.save()
            return make_response(jsonify({
                "status": "OK",
                "message": "Checked in successfully",
                "data": _serialize(record)
            }), 201)

        if action == 'CHECK_OUT':
            if not record or not record.checkIn:
                return make_response(jsonify({"status": "ERROR", "message": "No check-in found for today"}), 422)
            if record.checkOut:
                return make_response(jsonify({"status": "ERROR", "message": "Already checked out"}), 409)
            record.checkOut = now
            record.calculate_hours()
            if body.get('notes'):
                record.notes = body.get('notes')
            record.save()
            return make_response(jsonify({
                "status": "OK",
                "message": "Checked out successfully",
                "data": _serialize(record)
            }))

        return make_response(jsonify({"status": "ERROR", "message": "Unsupported action"}), 422)


class AttendanceSummaryResource(Resource):
    def get(self):
        today = datetime.date.today()
        month_start = today.replace(day=1)
        records = Attendance.objects(workDate__gte=month_start, workDate__lte=today, isDeleted=False)
        present = records.filter(status__in=['PRESENT', 'REMOTE', 'LATE']).count()
        absent = records.filter(status='ABSENT').count()
        late = records.filter(status='LATE').count()
        remote = records.filter(workMode='REMOTE').count()
        avg_hours = 0.0
        hour_values = [r.totalHours for r in records if r.totalHours]
        if hour_values:
            avg_hours = round(sum(hour_values) / len(hour_values), 2)

        return make_response(jsonify({
            "status": "OK",
            "data": {
                "month": today.strftime('%Y-%m'),
                "present": present,
                "absent": absent,
                "late": late,
                "remote": remote,
                "averageHours": avg_hours,
                "totalRecords": records.count()
            }
        }))
