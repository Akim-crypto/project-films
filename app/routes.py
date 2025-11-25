from flask import Blueprint, request, jsonify, abort
from .models import Movie, Genre , Auditorium , SeatModel , Showtime
from .extensions import db
import uuid

movies_bp = Blueprint('movies', __name__)

@movies_bp.route('/movies', methods=['GET'])
def get_movies():
    movies = Movie.query.all()
    return jsonify([{
        'id': m.id,
        'title': m.title,
        'description': m.description,
        'poster_url': m.poster_url,
        'created_at': m.created_at.isoformat()
    } for m in movies])

@movies_bp.route('/movies/<string:id>', methods=['GET'])
def get_movie(id):
    movie = Movie.query.get(id)
    if not movie:
        abort(404)
    return jsonify({
        'id': movie.id,
        'title': movie.title,
        'description': movie.description,
        'poster_url': movie.poster_url,
        'created_at': movie.created_at.isoformat()
    })

@movies_bp.route('/movies', methods=['POST'])
def create_movie():
    data = request.json
    if not data.get('title'):
        return jsonify({'error': 'Title required'}), 400
    new_movie = Movie(
        id=str(uuid.uuid4()),
        title=data['title'],
        description=data.get('description'),
        poster_url=data.get('poster_url')
    )
    db.session.add(new_movie)
    db.session.commit()
    return jsonify({'id': new_movie.id}), 201

@movies_bp.route('/movies/<string:id>', methods=['PUT'])
def update_movie(id):
    movie = Movie.query.get(id)
    if not movie:
        abort(404)
    data = request.json
    movie.title = data.get('title', movie.title)
    movie.description = data.get('description', movie.description)
    movie.poster_url = data.get('poster_url', movie.poster_url)
    db.session.commit()
    return jsonify({'message': 'Movie updated'})

@movies_bp.route('/movies/<string:id>', methods=['DELETE'])
def delete_movie(id):
    movie = Movie.query.get(id)
    if not movie:
        abort(404)
    db.session.delete(movie)
    db.session.commit()
    return jsonify({'message': 'Movie deleted'})


genres_bp = Blueprint('genres', __name__)

@genres_bp.route('/genres', methods=['GET'])
def get_genres():
    genres = Genre.query.all()
    return jsonify([{
        'id': g.id,
        'name': g.name,
        'description': g.description,
        'created_at': g.created_at.isoformat()
    } for g in genres])

@genres_bp.route('/genres', methods=['POST'])
def create_genre():
    data = request.json
    if not data.get('name'):
        return jsonify({'error': 'Name required'}), 400
    genre = Genre(
        id=str(uuid.uuid4()),
        name=data['name'],
        description=data.get('description')
    )
    db.session.add(genre)
    db.session.commit()
    return jsonify({'id': genre.id}), 201

@genres_bp.route('/genres/<string:id>', methods=['PUT'])
def update_genre(id):
    genre = Genre.query.get(id)
    if not genre:
        abort(404)
    data = request.json
    genre.name = data.get('name', genre.name)
    genre.description = data.get('description', genre.description)
    db.session.commit()
    return jsonify({'message': 'Genre updated'})

@genres_bp.route('/genres/<string:id>', methods=['DELETE'])
def delete_genre(id):
    genre = Genre.query.get(id)
    if not genre:
        abort(404)
    db.session.delete(genre)
    db.session.commit()
    return jsonify({'message': 'Genre deleted'})


auditoriums_bp = Blueprint('auditoriums', __name__)

@auditoriums_bp.route('/auditoriums', methods=['GET'])
def get_auditoriums():
    auditoriums = Auditorium.query.all()
    return jsonify([{
        'id': a.id,
        'name': a.name,
        'capacity': a.capacity,
        'created_at': a.created_at.isoformat() if a.created_at else None
    } for a in auditoriums])

@auditoriums_bp.route('/auditoriums/<string:id>', methods=['GET'])
def get_auditorium(id):
    auditorium = Auditorium.query.get(id)
    if not auditorium:
        abort(404)
    return jsonify({
        'id': auditorium.id,
        'name': auditorium.name,
        'capacity': auditorium.capacity,
        'created_at': auditorium.created_at.isoformat() if auditorium.created_at else None
    })

@auditoriums_bp.route('/auditoriums', methods=['POST'])
def create_auditorium():
    data = request.json
    if not data.get('name') or not data.get('capacity'):
        return jsonify({'error': 'Name and capacity required'}), 400
    auditorium = Auditorium(
        id=str(uuid.uuid4()),
        name=data['name'],
        capacity=int(data['capacity']),
    )
    db.session.add(auditorium)
    db.session.commit()
    return jsonify({'id': auditorium.id}), 201

@auditoriums_bp.route('/auditoriums/<string:id>', methods=['PUT'])
def update_auditorium(id):
    auditorium = Auditorium.query.get(id)
    if not auditorium:
        abort(404)
    data = request.json
    auditorium.name = data.get('name', auditorium.name)
    if 'capacity' in data:
        auditorium.capacity = int(data['capacity'])
    db.session.commit()
    return jsonify({'message': 'Auditorium updated'})

@auditoriums_bp.route('/auditoriums/<string:id>', methods=['DELETE'])
def delete_auditorium(id):
    auditorium = Auditorium.query.get(id)
    if not auditorium:
        abort(404)
    db.session.delete(auditorium)
    db.session.commit()
    return jsonify({'message': 'Auditorium deleted'})



seat_models_bp = Blueprint('seat_models', __name__)

@seat_models_bp.route('/seat-models', methods=['GET'])
def get_seat_models():
    seats = SeatModel.query.all()
    return jsonify([{
        'id': s.id,
        'name': s.name,
        'text': s.text,
        'is_vip': s.is_vip,
        'created_at': s.created_at.isoformat() if s.created_at else None
    } for s in seats])

@seat_models_bp.route('/seat-models', methods=['POST'])
def create_seat_model():
    data = request.json
    seat_model = SeatModel(
        id=str(uuid.uuid4()),
        name=data['name'],
        text=data.get('text'),
        is_vip=bool(data.get('is_vip', False))
    )
    db.session.add(seat_model)
    db.session.commit()
    return jsonify({'id': seat_model.id}), 201

@seat_models_bp.route('/seat-models/<string:id>', methods=['PUT'])
def update_seat_model(id):
    model = SeatModel.query.get(id)
    if not model:
        abort(404)
    data = request.json
    model.name = data.get('name', model.name)
    model.text = data.get('text', model.text)
    if 'is_vip' in data:
        model.is_vip = bool(data['is_vip'])
    db.session.commit()
    return jsonify({'message': 'Seat model updated'})

@seat_models_bp.route('/seat-models/<string:id>', methods=['DELETE'])
def delete_seat_model(id):
    model = SeatModel.query.get(id)
    if not model:
        abort(404)
    db.session.delete(model)
    db.session.commit()
    return jsonify({'message': 'Seat model deleted'})


showtimes_bp = Blueprint('showtimes', __name__)

@showtimes_bp.route('/showtimes', methods=['GET'])
def get_showtimes():
    showtimes = Showtime.query.all()
    return jsonify([{
        'id': s.id,
        'movie_id': s.movie_id,
        'auditorium_id': s.auditorium_id,
        'start_time': s.start_time.isoformat() if s.start_time else None,
        'end_time': s.end_time.isoformat() if s.end_time else None,
        'ticket_price_cents': s.ticket_price_cents
    } for s in showtimes])

@showtimes_bp.route('/showtimes', methods=['POST'])
def create_showtime():
    data = request.json
    try:
        showtime = Showtime(
            id=str(uuid.uuid4()),
            movie_id=data['movie_id'],
            auditorium_id=data['auditorium_id'],
            start_time=datetime.fromisoformat(data['start_time']),
            end_time=datetime.fromisoformat(data['end_time']),
            ticket_price_cents=int(data['ticket_price_cents'])
        )
        db.session.add(showtime)
        db.session.commit()
        return jsonify({'id': showtime.id}), 201
    except Exception:
        return jsonify({'error': 'Invalid input'}), 400

@showtimes_bp.route('/showtimes/<id>', methods=['PUT'])
def update_showtime(id):
    showtime = Showtime.query.get(id)
    if not showtime:
        abort(404)
    data = request.json
    if 'start_time' in data:
        showtime.start_time = datetime.fromisoformat(data['start_time'])
    if 'end_time' in data:
        showtime.end_time = datetime.fromisoformat(data['end_time'])
    if 'ticket_price_cents' in data:
        showtime.ticket_price_cents = int(data['ticket_price_cents'])
    db.session.commit()
    return jsonify({'message': 'Showtime updated'})

@showtimes_bp.route('/showtimes/<id>', methods=['DELETE'])
def delete_showtime(id):
    showtime = Showtime.query.get(id)
    if not showtime:
        abort(404)
    db.session.delete(showtime)
    db.session.commit()
    return jsonify({'message': 'Showtime deleted'})

@showtimes_bp.route('/movies/<movie_id>/showtimes', methods=['GET'])  # <-- ВАЖНО: без типа!
def get_showtimes_by_movie(movie_id):
    showtimes = Showtime.query.filter_by(movie_id=movie_id).all()
    return jsonify([{
        'id': s.id,
        'auditorium_id': s.auditorium_id,
        'start_time': s.start_time.isoformat() if s.start_time else None,
        'end_time': s.end_time.isoformat() if s.end_time else None,
        'ticket_price_cents': s.ticket_price_cents
    } for s in showtimes])