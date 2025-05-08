import mongoengine as me
from model.base import BaseModel


class Holiday(BaseModel):
    meta = {
        'collection': 'Holiday',
        'indexes': [
            {'fields': ['date', 'region'], 'unique': True}
        ]
    }
    name = me.StringField(required=True)
    date = me.DateField(required=True)
    region = me.StringField(default='GLOBAL')
    holidayType = me.StringField(default='PUBLIC', choices=('PUBLIC', 'OPTIONAL', 'COMPANY'))
    description = me.StringField()
    isDeleted = me.BooleanField(default=False)
