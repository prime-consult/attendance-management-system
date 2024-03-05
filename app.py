from flask import Flask
from flask_restful import Api
from flask_jwt_extended import JWTManager

from controller.register import TestResource, RegisterAccountResource, LoginAccountResource
from controller.user import UserResource, AdminDebugUserResource, OrgUserResource
from controller.department import DepartmentResource
from controller.attendance import AttendanceResource, AttendanceSummaryResource
from controller.leave import LeaveResource, LeaveBalanceResource
from controller.shift import ShiftResource, ShiftAssignmentResource
from controller.holiday import HolidayResource
from controller.notification import NotificationResource
from controller.report import AttendanceReportResource, TimesheetResource
from controller.face_attendance import FaceVerifyResource
from configuration.database import db


app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "ABGBHDGVFHG12343"
api = Api(app)
jwt = JWTManager(app)

# Auth & users
api.add_resource(TestResource, '/api/v1/test')
api.add_resource(RegisterAccountResource, '/api/v1/register')
api.add_resource(LoginAccountResource, '/api/v1/login')
api.add_resource(UserResource, '/api/v1/user')
api.add_resource(OrgUserResource, '/api/v1/orguser')
api.add_resource(AdminDebugUserResource, '/api/v1/debug/user')

# Core attendance domains
api.add_resource(DepartmentResource, '/api/v1/department')
api.add_resource(AttendanceResource, '/api/v1/attendance')
api.add_resource(AttendanceSummaryResource, '/api/v1/attendance/summary')
api.add_resource(LeaveResource, '/api/v1/leave')
api.add_resource(LeaveBalanceResource, '/api/v1/leave/balance')
api.add_resource(ShiftResource, '/api/v1/shift')
api.add_resource(ShiftAssignmentResource, '/api/v1/shift/assignment')
api.add_resource(HolidayResource, '/api/v1/holiday')
api.add_resource(NotificationResource, '/api/v1/notification')
api.add_resource(AttendanceReportResource, '/api/v1/report/attendance')
api.add_resource(TimesheetResource, '/api/v1/report/timesheet')
api.add_resource(FaceVerifyResource, '/api/v1/attendance/face-verify')


def initialiseDb(app):
    app.config['MONGODB_SETTINGS'] = [{
        'db': 'atndmgmnt',
        'host': 'localhost',
        'port': 27017
    }]
    db.init_app(app)


if __name__ == "__main__":
    initialiseDb(app)
    app.run(debug="true", use_reloader=False)
