# Routes for Recieving Fingerprints
from flask import Blueprint, request, jsonify

bp = Blueprint('fingerprint', __name__, url_prefix='/api/fingerprint')

@bp.route('/', methods=['POST'])
def recieve_scan():
    data = request.get_json()
    return jsonify({
        'message': 'Recieved Scan',
        'data': data
    }), 201
