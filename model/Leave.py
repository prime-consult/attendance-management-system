import datetime
import mongoengine as me
from model.base import BaseModel
from model.User import Users


class LeaveRequest(BaseModel):
    meta = {'collection': 'LeaveRequest'}
    employee = me.ReferenceField(Users, required=True)
    leaveType = me.StringField(
        required=True,
        choices=('ANNUAL', 'SICK', 'CASUAL', 'UNPAID', 'MATERNITY', 'PATERNITY', 'COMP-OFF')
    )
    startDate = me.DateField(required=True)
    endDate = me.DateField(required=True)
    days = me.FloatField(required=True)
    reason = me.StringField()
    status = me.StringField(default='PENDING', choices=('PENDING', 'APPROVED', 'REJECTED', 'CANCELLED'))
    reviewedBy = me.ReferenceField(Users)
    reviewedAt = me.DateTimeField()
    reviewNotes = me.StringField()
    createdAt = me.DateTimeField(default=datetime.datetime.utcnow)
    isDeleted = me.BooleanField(default=False)


class LeaveBalance(BaseModel):
    meta = {
        'collection': 'LeaveBalance',
        'indexes': [
            {'fields': ['employee', 'year'], 'unique': True}
        ]
    }
    employee = me.ReferenceField(Users, required=True)
    year = me.IntField(required=True)
    annual = me.FloatField(default=20.0)
    sick = me.FloatField(default=10.0)
    casual = me.FloatField(default=7.0)
    usedAnnual = me.FloatField(default=0.0)
    usedSick = me.FloatField(default=0.0)
    usedCasual = me.FloatField(default=0.0)
