from flask import Blueprint, render_template, request
from models import NearbyPlace

nearby_bp = Blueprint('nearby', __name__)

@nearby_bp.route('/nearby')
def discover_nearby():
    place_type = request.args.get('type', 'All')
    search_q = request.args.get('q', '').strip()

    query = NearbyPlace.query

    if place_type != 'All' and place_type:
        query = query.filter_by(type=place_type)

    if search_q:
        query = query.filter(
            (NearbyPlace.name.ilike(f"%{search_q}%")) |
            (NearbyPlace.address.ilike(f"%{search_q}%")) |
            (NearbyPlace.description.ilike(f"%{search_q}%"))
        )

    places = query.order_by(NearbyPlace.place_id.asc()).all()
    return render_template('nearby.html', places=places, current_type=place_type, search_q=search_q)
