import datetime
from flask import jsonify, make_response
from flask_restful import Resource, request
from model.Notification import Notification
from model.User import Users


def _serialize(item):
    data = item.to_dict_resp()
    data['id'] = str(item.id)
    data['recipientId'] = str(item.recipient.id) if item.recipient else None
    return data


class NotificationResource(Resource):
    def get(self):
        recipient_id = request.args.get('recipientId')
        filters = {'isDeleted': False}
        if recipient_id:
            filters['recipient'] = recipient_id
        unread_only = request.args.get('unreadOnly') == 'true'
        if unread_only:
            filters['isRead'] = False
        items = Notification.objects(**filters).order_by('-createdAt').limit(100)
        return make_response(jsonify({"status": "OK", "data": [_serialize(i) for i in items]}))

    def post(self):
        body = request.get_json() or {}
        recipient = Users.objects(id=body.get('recipientId')).first()
        if not recipient:
            return make_response(jsonify({"status": "ERROR", "message": "Recipient not found"}), 404)
        title = (body.get('title') or '').strip()
        message = (body.get('message') or '').strip()
        if not title or not message:
            return make_response(jsonify({"status": "ERROR", "message": "title and message are required"}), 422)

        note = Notification(
            recipient=recipient,
            title=title,
            message=message,
            category=body.get('category', 'GENERAL'),
            link=body.get('link'),
            createdAt=datetime.datetime.utcnow()
        ).save()
        return make_response(jsonify({"status": "OK", "message": "Notification created", "data": _serialize(note)}), 201)

    def put(self):
        body = request.get_json() or {}
        note = Notification.objects(id=body.get('id'), isDeleted=False).first()
        if not note:
            return make_response(jsonify({"status": "ERROR", "message": "Notification not found"}), 404)
        note.isRead = bool(body.get('isRead', True))
        note.save()
        return make_response(jsonify({"status": "OK", "message": "Notification updated", "data": _serialize(note)}))
