from .extensions import db
from datetime import datetime

class Genre(db.Model):
    __tablename__ = 'genres'
    id = db.Column(db.String(36), primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Movie(db.Model):
    __tablename__ = 'movies'
    id = db.Column(db.String(36), primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    poster_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Auditorium(db.Model):
    __tablename__ = 'auditoriums'
    id = db.Column(db.String(36), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime)


class SeatModel(db.Model):
    __tablename__ = 'seat_models'
    id = db.Column(db.String(36), primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    text = db.Column(db.String(100))  # Это описание/доп.инфо
    is_vip = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime)

class Showtime(db.Model):
    __tablename__ = 'showtimes'
    id = db.Column(db.String(36), primary_key=True)
    movie_id = db.Column(db.String(36), nullable=False)
    auditorium_id = db.Column(db.String(36), nullable=False)
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    ticket_price_cents = db.Column(db.BigInteger, nullable=False)

