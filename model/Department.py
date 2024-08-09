import mongoengine as me
from model.base import BaseModel


class Department(BaseModel):
    meta = {'collection': 'Department'}
    name = me.StringField(required=True, unique=True)
    code = me.StringField(required=True, unique=True)
    description = me.StringField()
    managerEmail = me.StringField()
    isActive = me.BooleanField(default=True)
    isDeleted = me.BooleanField(default=False)
