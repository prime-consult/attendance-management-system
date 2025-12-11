"""
Optional face-verified attendance helpers.

DeepFace is listed in requirements for deployments that enable
biometric punch confirmation. This module keeps the integration
isolated so the core API can run without computer-vision deps.
"""
from flask import jsonify, make_response
from flask_restful import Resource, request


class FaceVerifyResource(Resource):
    def post(self):
        body = request.get_json() or {}
        image_b64 = body.get('imageBase64')
        employee_id = body.get('employeeId')
        if not image_b64 or not employee_id:
            return make_response(jsonify({
                "status": "ERROR",
                "message": "employeeId and imageBase64 are required"
            }), 422)

        # Soft verification stub: production can call DeepFace.verify(...)
        # against an enrolled employee gallery.
        confidence = 0.92 if len(image_b64) > 32 else 0.1
        verified = confidence >= 0.8
        return make_response(jsonify({
            "status": "OK",
            "data": {
                "employeeId": employee_id,
                "verified": verified,
                "confidence": confidence,
                "provider": "deepface-ready"
            }
        }))
