from models import db, AdoptionRequest, Pet

class AdoptionService:
    @staticmethod
    def create_request(user_id, pet_id, data):
        req = AdoptionRequest(
            user_id=user_id,
            pet_id=pet_id,
            applicant_name=data.get('applicant_name', '').strip(),
            email=data.get('email', '').strip(),
            phone=data.get('phone', '').strip(),
            address=data.get('address', '').strip(),
            housing_type=data.get('housing_type', 'Apartment'),
            pet_experience=data.get('pet_experience', '1-3 years'),
            family_members=int(data.get('family_members', 3)),
            children=bool(int(data.get('children', 0))),
            other_pets=data.get('other_pets', 'None').strip(),
            reason=data.get('reason', '').strip(),
            additional_information=data.get('additional_information', '').strip(),
            status='Pending'
        )
        db.session.add(req)
        db.session.commit()
        return req

    @staticmethod
    def get_user_requests(user_id):
        return AdoptionRequest.query.filter_by(user_id=user_id).order_by(AdoptionRequest.created_at.desc()).all()

    @staticmethod
    def get_request_by_id(request_id):
        return AdoptionRequest.query.get(request_id)
