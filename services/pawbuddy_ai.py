import random
from models import Pet, Shelter

class PawBuddyAI:
    FIRST_AID_KB = {
        "bleeding": {
            "title": "Emergency First Aid: Bleeding Wound",
            "severity": "HIGH",
            "icon": "fa-tint",
            "steps": [
                "Stay calm and approach the animal slowly so they do not bite out of fear.",
                "Apply gentle, firm pressure directly on the wound using a clean cloth or sterile gauze.",
                "Do NOT use human painkillers (paracetamol/ibuprofen are toxic to animals).",
                "Keep the animal warm with a towel or blanket to prevent hypothermic shock.",
                "Submit an emergency report with your exact GPS location on PawConnect right away."
            ]
        },
        "hit_by_car": {
            "title": "Emergency First Aid: Road Accident / Fractures / Trauma",
            "severity": "CRITICAL",
            "icon": "fa-car-crash",
            "steps": [
                "Ensure your own safety from oncoming traffic before approaching.",
                "Muzzle or wrap the dog's mouth loosely with a cloth ONLY if safe, as injured animals may snap defensively.",
                "Do not twist the spine or bend fractured limbs. Slide a flat cardboard or blanket underneath as a makeshift stretcher.",
                "Keep the animal still in a quiet, cushioned spot.",
                "Submit a Critical Rescue Report on PawConnect with photo for emergency dispatch."
            ]
        },
        "heatstroke": {
            "title": "Emergency First Aid: Heatstroke & Severe Dehydration",
            "severity": "HIGH",
            "icon": "fa-temperature-high",
            "steps": [
                "Move the animal immediately to a cool, shaded or air-conditioned area.",
                "Wet the animal's paws, ears, and belly with cool or room-temperature water (do NOT use freezing ice).",
                "Offer small sips of cool water or electrolyte solution—never force water down their throat.",
                "Fan the animal gently to accelerate evaporative cooling.",
                "Submit a rescue alert so our NGO ambulance can administer IV fluids if necessary."
            ]
        },
        "abandoned_puppies_kittens": {
            "title": "Emergency First Aid: Abandoned Neonatal Puppies / Kittens",
            "severity": "MEDIUM",
            "icon": "fa-paw",
            "steps": [
                "Observe from a safe distance for 1-2 hours first; mother dogs/cats often forage for food.",
                "If mother does not return, keep babies warm using a blanket or warm water bottle wrapped in cloth.",
                "NEVER feed cow milk to puppies or kittens (it induces deadly diarrhea). Use puppy/kitten formula or lukewarm boiled water.",
                "Submit a rescue report so a foster parent or nursing mother can be arranged immediately."
            ]
        },
        "poisoning": {
            "title": "Emergency First Aid: Suspected Poisoning / Chemical Ingestion",
            "severity": "CRITICAL",
            "icon": "fa-skull-crossbones",
            "steps": [
                "Try to safely identify what was ingested (pesticide, rat poison, chocolate, detergent) and snap a photo.",
                "Do NOT induce vomiting without specific vet instructions (caustic liquids burn the esophagus twice).",
                "Rinse the animal's mouth with clean water if safe to do so.",
                "Rush to the nearest partner hospital or submit an immediate rescue report."
            ]
        }
    }

    ADOPTION_GUIDE_KB = {
        "process": [
            "1. Explore Available Pets with verified health & vaccination histories.",
            "2. Submit an Online Adoption Application detailing your living situation.",
            "3. Shelter NGO interaction & virtual/in-person home orientation.",
            "4. Bond with your new furry companion during the Meet & Greet.",
            "5. Welcome your new companion home with adoption certification and microchip support."
        ],
        "preparation_checklist": [
            "Secure balconies, windows, and remove poisonous houseplants (lilies, aloe, etc.).",
            "Set up food & water bowls, high-nutrition food, cozy bed, and age-appropriate toys.",
            "Keep an emergency vet contact and 24/7 animal hospital number handy.",
            "Prepare a quiet, safe adjustment zone for the pet's first 48-72 hours."
        ]
    }

    def match_pets(self, answers):
        query = Pet.query.filter(Pet.status == 'available')
        
        preferred_species = answers.get('preferred_species', 'Any')
        if preferred_species and preferred_species != 'Any':
            query = query.filter(Pet.species == preferred_species)
            
        pets = query.all()
        scored_pets = []

        home_type = answers.get('home_type', 'apartment')
        activity = answers.get('activity_level', 'moderate')
        has_kids = answers.get('has_kids', False)
        other_pets = answers.get('other_pets', False)
        time_alone = int(answers.get('time_alone_hours', 4))

        for pet in pets:
            score = 70

            if home_type == 'apartment':
                if pet.size == 'Small':
                    score += 15
                elif pet.size == 'Medium':
                    score += 8
                elif pet.size == 'Large':
                    score -= 10
            else:
                score += 12

            if activity == 'high':
                if pet.energy_level == 'High':
                    score += 15
                elif pet.energy_level == 'Moderate':
                    score += 10
            elif activity == 'low':
                if pet.energy_level == 'Low':
                    score += 15
                elif pet.energy_level == 'High':
                    score -= 15
            else:
                if pet.energy_level == 'Moderate':
                    score += 15

            if has_kids:
                if pet.good_with_kids:
                    score += 12
                else:
                    score -= 20

            if other_pets:
                if pet.good_with_pets:
                    score += 10
                else:
                    score -= 15

            if time_alone > 6:
                if pet.species == 'Cat':
                    score += 10
                elif pet.age_years < 1:
                    score -= 10

            final_score = max(50, min(99, score))
            
            reasons = []
            if pet.good_with_kids and has_kids:
                reasons.append("Great with children")
            if pet.size == 'Small' and home_type == 'apartment':
                reasons.append("Compact size fits apartment living")
            if pet.energy_level == activity.capitalize():
                reasons.append(f"Matches your {activity} lifestyle")
            if pet.vaccination_status == 'Fully Vaccinated':
                reasons.append("Fully vaccinated & medical check done")
            if not reasons:
                reasons.append("Friendly temperament and ready for adoption")

            scored_pets.append({
                'pet': pet.to_dict(),
                'compatibility_score': final_score,
                'reasons': reasons
            })

        scored_pets.sort(key=lambda x: x['compatibility_score'], reverse=True)
        return scored_pets[:6]

    def get_triage_guidance(self, query_text):
        text = query_text.lower()
        if any(k in text for k in ['bleed', 'blood', 'cut', 'wound', 'bite', 'gash', 'bleeding']):
            return self.FIRST_AID_KB['bleeding']
        elif any(k in text for k in ['accident', 'car', 'hit', 'run over', 'fracture', 'broken', 'trauma', 'injured leg']):
            return self.FIRST_AID_KB['hit_by_car']
        elif any(k in text for k in ['heat', 'sun', 'panting', 'dehydrat', 'hot', 'exhaust', 'faint']):
            return self.FIRST_AID_KB['heatstroke']
        elif any(k in text for k in ['puppy', 'puppies', 'kitten', 'kittens', 'baby', 'neonatal', 'abandoned baby']):
            return self.FIRST_AID_KB['abandoned_puppies_kittens']
        elif any(k in text for k in ['poison', 'toxic', 'vomit', 'foam', 'chemical', 'rat poison', 'swallowed']):
            return self.FIRST_AID_KB['poisoning']
        return None

    def respond(self, message, context=None):
        msg = message.strip().lower()

        triage = self.get_triage_guidance(msg)
        if triage:
            steps_formatted = "\n".join([f"• {s}" for s in triage['steps']])
            return {
                'type': 'triage',
                'title': triage['title'],
                'severity': triage['severity'],
                'reply': f"**{triage['title']}** (Urgency: {triage['severity']})\n\n{steps_formatted}\n\n🚨 **Immediate Action**: Please [Report Emergency Rescue](/rescue/report) with your current GPS location so our nearest shelter team can dispatch an ambulance."
            }

        if any(k in msg for k in ['how to adopt', 'adoption process', 'steps to adopt', 'adopt a pet', 'adoption fee', 'adoption rules', 'adoption work', 'how do i adopt', 'adoption journey']):
            steps = "\n".join(self.ADOPTION_GUIDE_KB['process'])
            return {
                'type': 'adoption_guidance',
                'title': 'PawConnect Adoption Journey',
                'reply': f"Adopting a pet on PawConnect is easy and transparent:\n\n{steps}\n\nBrowse all ready-to-home animals on [Browse Pets](/pets/browse)!"
            }

        if any(k in msg for k in ['checklist', 'prepare', 'pet proof', 'supplies', 'what to buy']):
            chk = "\n".join([f"✅ {item}" for item in self.ADOPTION_GUIDE_KB['preparation_checklist']])
            return {
                'type': 'adoption_checklist',
                'title': 'New Pet Preparation Checklist',
                'reply': f"Before welcoming your rescue pet, ensure:\n\n{chk}"
            }

        if any(k in msg for k in ['find dog', 'find cat', 'recommend', 'match', 'suggestion', 'looking for a dog', 'looking for a cat', 'puppy', 'kitten', 'adopt dog', 'adopt cat']):
            species = 'Dog' if ('dog' in msg or 'puppy' in msg) else ('Cat' if ('cat' in msg or 'kitten' in msg) else 'Any')
            recommendations = self.match_pets({'preferred_species': species, 'home_type': 'apartment'})
            
            if recommendations:
                cards = [f"🐾 **{r['pet']['name']}** ({r['pet']['breed']}, {r['pet']['age_display']}) - **{r['compatibility_score']}% Match** [View Profile](/pets/{r['pet']['id']})" for r in recommendations[:3]]
                cards_str = "\n".join(cards)
                return {
                    'type': 'recommendations',
                    'title': 'Top Pet Recommendations for You',
                    'reply': f"Here are wonderful pets looking for a loving home:\n\n{cards_str}\n\n✨ Try our full [PawBuddy AI Studio Matcher](/pawbuddy/studio) for custom lifestyle scoring!",
                    'pets': [r['pet'] for r in recommendations[:3]]
                }

        if any(k in msg for k in ['report', 'injured', 'abandoned', 'stray', 'emergency', 'rescue animal', 'help animal']):
            return {
                'type': 'rescue_help',
                'title': 'Emergency Animal Rescue Reporting',
                'reply': "To report an animal in distress:\n1. Go to [Report Rescue](/rescue/report).\n2. Take or upload a photo of the animal.\n3. Let your device detect GPS coordinates (or pinpoint on the map).\n4. Submit the report. Our system immediately alerts the closest NGO rescue vehicle!"
            }

        if any(k in msg for k in ['shelter', 'ngo', 'nearest', 'volunteer', 'donate', 'map', 'hospital']):
            return {
                'type': 'general_info',
                'title': 'Shelters & Welfare Services',
                'reply': "PawConnect coordinates with verified animal welfare groups across the city:\n\n• [Explore Nearby Shelters Map](/shelters/map)\n• [Online Donation & Medical Fund](/donate)\n• [Lost & Found Pets Community](/lost-found)"
            }

        greetings = [
            "Hello! I am **PawBuddy**, your 24/7 AI companion on PawConnect. 🐶🐱\n\nI can assist you with:\n• **Pet Compatibility & Recommendations**\n• **Step-by-step Adoption Guidance**\n• **Emergency Rescue & First-Aid Triage**\n• **Locating Nearest Shelters & Hospitals**\n\nHow can I help you today?",
            "Woof! 🐾 Welcome to PawConnect! I am **PawBuddy**. Ask me anything about adopting a pet, caring for an animal, or reporting an emergency rescue case."
        ]
        return {
            'type': 'chat',
            'title': 'PawBuddy AI Assistant',
            'reply': random.choice(greetings)
        }

pawbuddy = PawBuddyAI()
