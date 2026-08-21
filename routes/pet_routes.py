from flask import Blueprint, render_template, request, jsonify, abort
from services.pet_service import PetService

pet_bp = Blueprint('pets', __name__)

@pet_bp.route('/adopt')
@pet_bp.route('/pets')
def adopt_list():
    species = request.args.get('species', 'All')
    breed = request.args.get('breed', 'All')
    gender = request.args.get('gender', 'All')
    size = request.args.get('size', 'All')
    vaccination = request.args.get('vaccination', 'All')
    availability = request.args.get('availability', 'All')
    search_q = request.args.get('q', '').strip()

    pets = PetService.get_all_pets(
        species=species,
        breed=breed,
        gender=gender,
        size=size,
        vaccination=vaccination,
        availability=availability,
        search_query=search_q
    )

    return render_template(
        'adopt.html',
        pets=pets,
        active_species=species,
        active_breed=breed,
        active_gender=gender,
        active_size=size,
        active_vaccination=vaccination,
        active_availability=availability,
        search_q=search_q
    )


@pet_bp.route('/pets/<int:pet_id>')
def pet_details(pet_id):
    pet = PetService.get_pet_by_id(pet_id)
    if not pet:
        abort(404)
    return render_template('pet_details.html', pet=pet)


@pet_bp.route('/api/pets/filter')
def api_pets_filter():
    species = request.args.get('species', 'All')
    gender = request.args.get('gender', 'All')
    size = request.args.get('size', 'All')
    vaccination = request.args.get('vaccination', 'All')
    search_q = request.args.get('q', '').strip()

    pets = PetService.get_all_pets(
        species=species,
        gender=gender,
        size=size,
        vaccination=vaccination,
        search_query=search_q
    )

    return jsonify([p.to_dict() for p in pets])
