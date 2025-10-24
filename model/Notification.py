import datetime
import mongoengine as me
from model.base import BaseModel
from model.User import Users


class Notification(BaseModel):
    meta = {'collection': 'Notification'}
    recipient = me.ReferenceField(Users, required=True)
    title = me.StringField(required=True)
    message = me.StringField(required=True)
    category = me.StringField(
        default='GENERAL',
        choices=('GENERAL', 'ATTENDANCE', 'LEAVE', 'SHIFT', 'HOLIDAY', 'SYSTEM')
    )
    isRead = me.BooleanField(default=False)
    createdAt = me.DateTimeField(default=datetime.datetime.utcnow)
    link = me.StringField()
    isDeleted = me.BooleanField(default=False)
