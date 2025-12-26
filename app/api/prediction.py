# Routes for Prediction
from flask import Blueprint, request, jsonify

bp = Blueprint('prediction', __name__, url_prefix='/api/prediction')

@bp.route('/', methods=['POST'])
def create_prediction():
    return "<p>Hello from Prediction</p>"