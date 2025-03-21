import mongoengine as me
from model.base import BaseModel
from model.User import Users
from model.Department import Department


class Shift(BaseModel):
    meta = {'collection': 'Shift'}
    name = me.StringField(required=True, unique=True)
    code = me.StringField(required=True, unique=True)
    startTime = me.StringField(required=True)  # HH:MM
    endTime = me.StringField(required=True)    # HH:MM
    graceMinutes = me.IntField(default=15)
    breakMinutes = me.IntField(default=60)
    isNightShift = me.BooleanField(default=False)
    isActive = me.BooleanField(default=True)
    isDeleted = me.BooleanField(default=False)


class ShiftAssignment(BaseModel):
    meta = {'collection': 'ShiftAssignment'}
    employee = me.ReferenceField(Users, required=True)
    shift = me.ReferenceField(Shift, required=True)
    department = me.ReferenceField(Department)
    effectiveFrom = me.DateField(required=True)
    effectiveTo = me.DateField()
    isActive = me.BooleanField(default=True)
