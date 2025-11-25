from flask import Flask
from .extensions import db
from .routes import movies_bp, genres_bp, auditoriums_bp, seat_models_bp , showtimes_bp

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:111111@localhost/films'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)

    from .routes import movies_bp, genres_bp
    app.register_blueprint(movies_bp)
    app.register_blueprint(genres_bp)
    app.register_blueprint(auditoriums_bp)
    app.register_blueprint(seat_models_bp)
    app.register_blueprint(showtimes_bp)
    return app
