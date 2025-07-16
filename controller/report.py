import datetime
from collections import defaultdict
from flask import jsonify, make_response
from flask_restful import Resource, request
from model.Attendance import Attendance
from model.Leave import LeaveRequest
from model.User import Users


class AttendanceReportResource(Resource):
    def get(self):
        args = request.args
        from_date = args.get('fromDate')
        to_date = args.get('toDate')
        today = datetime.date.today()
        if not from_date:
            from_date = today.replace(day=1)
        else:
            from_date = datetime.datetime.strptime(from_date, '%Y-%m-%d').date()
        if not to_date:
            to_date = today
        else:
            to_date = datetime.datetime.strptime(to_date, '%Y-%m-%d').date()

        records = Attendance.objects(workDate__gte=from_date, workDate__lte=to_date, isDeleted=False)
        by_status = defaultdict(int)
        by_employee = defaultdict(lambda: {'present': 0, 'hours': 0.0, 'late': 0})

        for record in records:
            by_status[record.status] += 1
            key = str(record.employee.id) if record.employee else 'unknown'
            if record.status in ('PRESENT', 'REMOTE', 'LATE', 'HALF-DAY'):
                by_employee[key]['present'] += 1
            if record.status == 'LATE':
                by_employee[key]['late'] += 1
            by_employee[key]['hours'] += record.totalHours or 0

        employee_rows = []
        for emp_id, stats in by_employee.items():
            user = Users.objects(id=emp_id).first() if emp_id != 'unknown' else None
            employee_rows.append({
                'employeeId': emp_id,
                'email': getattr(user, 'email', None),
                'name': ' '.join(filter(None, [
                    getattr(user, 'firstName', None),
                    getattr(user, 'lastName', None)
                ])) if user else None,
                'presentDays': stats['present'],
                'lateDays': stats['late'],
                'totalHours': round(stats['hours'], 2)
            })

        leave_count = LeaveRequest.objects(
            startDate__lte=to_date,
            endDate__gte=from_date,
            status='APPROVED',
            isDeleted=False
        ).count()

        return make_response(jsonify({
            "status": "OK",
            "data": {
                "fromDate": str(from_date),
                "toDate": str(to_date),
                "statusBreakdown": dict(by_status),
                "employees": employee_rows,
                "approvedLeaves": leave_count,
                "totalAttendanceRows": records.count()
            }
        }))


class TimesheetResource(Resource):
    def get(self):
        employee_id = request.args.get('employeeId')
        month = request.args.get('month')  # YYYY-MM
        if not employee_id or not month:
            return make_response(jsonify({"status": "ERROR", "message": "employeeId and month (YYYY-MM) are required"}), 422)

        year, mon = [int(x) for x in month.split('-')]
        start = datetime.date(year, mon, 1)
        if mon == 12:
            end = datetime.date(year + 1, 1, 1) - datetime.timedelta(days=1)
        else:
            end = datetime.date(year, mon + 1, 1) - datetime.timedelta(days=1)

        records = Attendance.objects(
            employee=employee_id,
            workDate__gte=start,
            workDate__lte=end,
            isDeleted=False
        ).order_by('workDate')

        rows = []
        total_hours = 0.0
        for record in records:
            hours = record.totalHours or 0.0
            total_hours += hours
            rows.append({
                'date': str(record.workDate),
                'checkIn': str(record.checkIn) if record.checkIn else None,
                'checkOut': str(record.checkOut) if record.checkOut else None,
                'status': record.status,
                'workMode': record.workMode,
                'hours': hours,
                'faceVerified': record.faceVerified
            })

        return make_response(jsonify({
            "status": "OK",
            "data": {
                "employeeId": employee_id,
                "month": month,
                "entries": rows,
                "totalHours": round(total_hours, 2),
                "workingDays": len(rows)
            }
        }))
