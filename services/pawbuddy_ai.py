import os
import re
import random

class PawBuddyAI:
    def __init__(self):
        self.greetings = [
            "Hello there! 🐾 I am **PawBuddy**, your friendly pet adoption & care assistant. How can I help you and our furry friends today?",
            "Woof! Meow! 🐶🐱 Welcome to **PawConnect**! I am PawBuddy. Looking to adopt, care for a pet, or need pet advice?",
            "Hi! 🐾 PawBuddy at your service. Whether you want to know about adoption steps, dog/cat care, or pet health tips, just ask me!"
        ]
        
        self.intents = [
            {
                'keywords': ['adopt', 'adoption process', 'how to adopt', 'steps', 'procedure', 'how it works', 'requirement'],
                'reply': "### 🐾 How to Adopt on PawConnect (5 Easy Steps):\n\n"
                         "1. **Explore Pets**: Visit the **Adopt** tab and filter by dogs, cats, or other lovely animals.\n"
                         "2. **Choose Your Match**: Click **View Details** on any pet (like Lucy, Bruno, Milo, or Rocky) to see their personality & vaccination status.\n"
                         "3. **Submit Application**: Fill out the short digital adoption form with your home details.\n"
                         "4. **Track Status**: Head over to **My Requests** to monitor your live status (**Pending ➔ Approved**).\n"
                         "5. **Welcome Home**: Bring your new best friend home and give them a loving forever home! 🏡❤️"
            },
            {
                'keywords': ['cost', 'fee', 'charge', 'price', 'money', 'free', 'pay'],
                'reply': "💖 **Adoption Policy**:\n\n"
                         "At PawConnect, we believe love should not have a price tag. Rescued and adoptable pets have **no commercial adoption fees**. Our sole mission is connecting loving families with animals in need!"
            },
            {
                'keywords': ['puppy', 'dog food', 'feed dog', 'diet', 'nutrition', 'eat', 'food'],
                'reply': "🦴 **Healthy Diet Guidelines for Pets**:\n\n"
                         "- **Puppies & Kittens**: Need high-protein growth food 3-4 times daily.\n"
                         "- **Adult Dogs**: High-quality kibble or balanced meals (boiled chicken, pumpkin, carrots, rice). Avoid onions, garlic, grapes, and chocolate!\n"
                         "- **Cats**: Obligate carnivores needing moisture-rich wet and dry food.\n"
                         "- **Hydration**: Ensure fresh, clean drinking water is always accessible."
            },
            {
                'keywords': ['vaccine', 'vaccination', 'shots', 'rabies', 'deworming', 'health'],
                'reply': "💉 **Essential Vaccination Schedule**:\n\n"
                         "- **For Dogs**: Core vaccines (DHPPi) at 6, 9 & 12 weeks, plus annual Anti-Rabies Vaccine and deworming every 3 months.\n"
                         "- **For Cats**: FVRCP/Tricat vaccine at 8 & 12 weeks, plus annual Rabies vaccine.\n"
                         "*All adoptable pets on PawConnect come with their verified vaccination status clearly listed!*"
            },
            {
                'keywords': ['lost', 'missing', 'found', 'lost pet', 'find pet'],
                'reply': "🚨 **Lost or Found a Pet?**\n\n"
                         "1. Navigate to our **Lost & Found** section in the top menu.\n"
                         "2. Click **Report Lost / Found Pet** to submit their photo, last seen area, and date.\n"
                         "3. The community noticeboard will immediately broadcast the notice to help reunite them!"
            },
            {
                'keywords': ['first time', 'beginner', 'new owner', 'preparation', 'tips', 'apartment'],
                'reply': "🏡 **Top 5 Tips for First-Time Pet Parents**:\n\n"
                         "1. **Pet-Proof Your Space**: Store away exposed wires, small swallowed objects, and toxic plants.\n"
                         "2. **Establish a Routine**: Consistent feeding and walking times build security quickly.\n"
                         "3. **The 3-3-3 Rule**: 3 days to decompress, 3 weeks to learn routine, 3 months to feel at home.\n"
                         "4. **Positive Reinforcement**: Reward good behavior with loving praise and healthy treats.\n"
                         "5. **Find a Local Vet**: Schedule an initial wellness check during the first week."
            },
            {
                'keywords': ['bruno', 'labrador', 'lucy', 'simba', 'milo', 'rocky', 'luna'],
                'reply': "🐾 **Featured PawConnect Pets**:\n\n"
                         "- **Lucy** (2 yrs | Female | Golden Retriever): Gentle, friendly, and great with families!\n"
                         "- **Simba** (1 yr | Male | Indie Cat): Calm, affectionate, and indoor-trained.\n"
                         "- **Rocky** (3 yrs | Male | Beagle): Energetic and sweet-natured!\n"
                         "- **Bruno** (2 yrs | Male | Labrador): Playful, loyal, and loves outdoor fetch!\n"
                         "- **Milo** (1 yr | Male | Indie Cat): Playful purr-machine who loves cuddles!\n\n"
                         "Check them out in the **Adopt** tab!"
            }
        ]

    def respond(self, message: str) -> dict:
        clean_msg = message.strip().lower()
        if not clean_msg:
            return {'reply': random.choice(self.greetings), 'type': 'greeting'}
            
        for item in self.intents:
            for kw in item['keywords']:
                if re.search(r'\b' + re.escape(kw) + r'\b', clean_msg):
                    return {'reply': item['reply'], 'type': 'matched'}
                    
        return {
            'reply': f"Thank you for asking! 🐾 Regarding **\"{message}\"**, PawConnect is here to help. "
                     f"You can browse adoptable pets in the **Adopt** tab, track applications in **My Requests**, or help missing pets in **Lost & Found**. "
                     f"Feel free to ask me anything about pet care tips, puppy diets, vaccination schedules, or adoption steps!",
            'type': 'general'
        }

pawbuddy = PawBuddyAI()
