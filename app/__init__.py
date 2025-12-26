from flask import Flask

def create_app():
    app = Flask(__name__)
    
    # Import and register blueprints
    from app.api import fingerprint, prediction
    
    app.register_blueprint(fingerprint.bp)
    app.register_blueprint(prediction.bp)
    
    # Health check endpoint
    @app.route('/')
    def index():
        return {'status': 'ok', 'message': 'API is running'}
    
    return app