import datetime
import mongoengine as me
from model.base import BaseModel
from model.User import Users


class Attendance(BaseModel):
    meta = {
        'collection': 'Attendance',
        'indexes': [
            {'fields': ['employee', 'workDate'], 'unique': True}
        ]
    }
    employee = me.ReferenceField(Users, required=True)
    workDate = me.DateField(required=True, default=datetime.date.today)
    checkIn = me.DateTimeField()
    checkOut = me.DateTimeField()
    status = me.StringField(default='PRESENT', choices=('PRESENT', 'ABSENT', 'LATE', 'HALF-DAY', 'REMOTE', 'ON-LEAVE'))
    workMode = me.StringField(default='OFFICE', choices=('OFFICE', 'REMOTE', 'HYBRID'))
    notes = me.StringField()
    location = me.StringField()
    faceVerified = me.BooleanField(default=False)
    totalHours = me.FloatField(default=0.0)
    isDeleted = me.BooleanField(default=False)

    def calculate_hours(self):
        if self.checkIn and self.checkOut:
            delta = self.checkOut - self.checkIn
            self.totalHours = round(delta.total_seconds() / 3600.0, 2)
        return self.totalHours
