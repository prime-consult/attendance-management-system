import datetime
from flask import jsonify, make_response
from flask_restful import Resource, request
from model.Holiday import Holiday


def _serialize(item):
    data = item.to_dict_resp()
    data['id'] = str(item.id)
    return data


class HolidayResource(Resource):
    def get(self):
        year = request.args.get('year')
        filters = {'isDeleted': False}
        items = Holiday.objects(**filters).order_by('date')
        if year:
            year = int(year)
            items = [i for i in items if i.date and i.date.year == year]
        else:
            items = list(items)
        return make_response(jsonify({"status": "OK", "data": [_serialize(i) for i in items]}))

    def post(self):
        body = request.get_json() or {}
        name = (body.get('name') or '').strip()
        date_str = body.get('date')
        if not name or not date_str:
            return make_response(jsonify({"status": "ERROR", "message": "name and date are required"}), 422)

        holiday_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
        region = body.get('region', 'GLOBAL')
        if Holiday.objects(date=holiday_date, region=region, isDeleted=False).count() > 0:
            return make_response(jsonify({"status": "ERROR", "message": "Holiday already exists for this date/region"}), 409)

        holiday = Holiday(
            name=name,
            date=holiday_date,
            region=region,
            holidayType=body.get('holidayType', 'PUBLIC'),
            description=body.get('description')
        ).save()
        return make_response(jsonify({"status": "OK", "message": "Holiday created", "data": _serialize(holiday)}), 201)

    def delete(self):
        body = request.get_json() or {}
        holiday = Holiday.objects(id=body.get('id'), isDeleted=False).first()
        if not holiday:
            return make_response(jsonify({"status": "ERROR", "message": "Holiday not found"}), 404)
        holiday.isDeleted = True
        holiday.save()
        return make_response(jsonify({"status": "OK", "message": "Holiday deleted"}))
