from models import db, Pet

class PetService:
    @staticmethod
    def get_featured_pets(limit=3):
        # Fetch exact 3 featured adoptable pets: Bruno (Labrador), Oliver (Siamese Cat), Sunny (Cockatiel)
        featured_names = ["Bruno", "Oliver", "Sunny"]
        featured = Pet.query.filter(Pet.name.in_(featured_names), Pet.availability == 'Available').all()
        if len(featured) < limit:
            fallback = Pet.query.filter_by(availability='Available').limit(limit).all()
            return fallback
        order_map = {name: i for i, name in enumerate(featured_names)}
        featured.sort(key=lambda p: order_map.get(p.name, 99))
        return featured[:limit]

    @staticmethod
    def get_all_pets(species=None, breed=None, gender=None, size=None, vaccination=None, availability=None, search_query=None):
        query = Pet.query

        if search_query and search_query.strip():
            q = f"%{search_query.strip()}%"
            query = query.filter(
                (Pet.name.ilike(q)) |
                (Pet.breed.ilike(q)) |
                (Pet.species.ilike(q)) |
                (Pet.description.ilike(q)) |
                (Pet.location.ilike(q))
            )

        if species and species.strip() and species.lower() != 'all':
            if species.lower() in ['dog', 'dogs']:
                query = query.filter_by(species='Dog')
            elif species.lower() in ['cat', 'cats']:
                query = query.filter_by(species='Cat')
            elif species.lower() in ['bird', 'birds']:
                query = query.filter_by(species='Bird')
            elif species.lower() in ['rabbit', 'rabbits']:
                query = query.filter_by(species='Rabbit')
            elif species.lower() in ['turtle', 'turtles']:
                query = query.filter((Pet.species.ilike('%turtle%')) | (Pet.breed.ilike('%turtle%')))
            elif species.lower() in ['other', 'others']:
                query = query.filter(~Pet.species.in_(['Dog', 'Cat', 'Bird', 'Rabbit', 'Turtle']))
            else:
                query = query.filter_by(species=species)

        if breed and breed.strip() and breed.lower() != 'all':
            query = query.filter(Pet.breed.ilike(f"%{breed.strip()}%"))

        if gender and gender.strip() and gender.lower() != 'all':
            query = query.filter_by(gender=gender.strip())

        if size and size.strip() and size.lower() != 'all':
            query = query.filter_by(size=size.strip())

        if vaccination and vaccination.strip() and vaccination.lower() != 'all':
            query = query.filter_by(vaccination_status=vaccination.strip())

        if availability and availability.strip() and availability.lower() != 'all':
            query = query.filter_by(availability=availability.strip())

        return query.order_by(Pet.pet_id.asc()).all()

    @staticmethod
    def get_pet_by_id(pet_id):
        return db.session.get(Pet, pet_id)
