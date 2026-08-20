# 🐾 PAWCONNECT — Pet Adoption & Rescue Portal
> **"Connecting Animals in Need with People Who Care"**  
> **Amity University Maharashtra, Mumbai**  
> *Amity School of Engineering and Technology | Department of Computer Science and Engineering*

---

## 🌟 System Overview
PawConnect is a comprehensive web portal designed to revolutionize animal welfare by bridging the gap between animals in distress, prospective pet adopters, and animal welfare organizations/shelters. The platform features intelligent pet matching, rapid emergency rescue dispatch with GPS geolocation, a dedicated NGO command center, and **PawBuddy**, an AI-powered assistant.

---

## 🏗️ System Architecture & Core Modules

### 1. 👤 User Module
- **User Authentication**: Secure registration and login with password hashing and session management.
- **Personal Profile**: Manage user details, view active and historical adoption applications, and track emergency rescue submissions.
- **Interactive Pet Browsing**: Explore available pets with multi-criteria filtering by species (Dog, Cat, Bird, Rabbit), breed, age, gender, size, and vaccination status.
- **Real-Time Request Tracker**: Visual step-by-step progress timelines for adoption and rescue submissions.

### 2. 🐶 Adoption Module
- **Detailed Pet Profiles**: Comprehensive pet records including breed, age, gender, energy level, behavior with children/other pets, and health history.
- **Health & Vaccination Records**: Tracks vaccination status, deworming, and special needs.
- **Adoption Request Workflow**: Multi-step application evaluating home environment, daily schedule, and prior pet experience.
- **Availability State Machine**: Live statuses (`available`, `pending`, `adopted`).

### 3. 🚨 Emergency Rescue Module
- **Incident Reporting**: Report injured animals, abandoned puppies/kittens, strays in danger, or animal cruelty.
- **Photo & Evidence Upload**: Upload incident photos with live image previews.
- **Geolocation & Mapping**: Browser GPS auto-detection and Leaflet interactive map pinpointing.
- **Automated Dispatch & Nearest Shelter Assignment**: Automatically calculates the nearest registered NGO based on coordinates.
- **Live Rescue Tracker & Treatment Log**: Transparent status updates (`Reported` ➔ `Triage` ➔ `Dispatched` ➔ `Rescued & Medical Care` ➔ `Sheltered`).

### 4. 🤖 AI Module — PawBuddy
- **AI Pet Compatibility Quiz**: Scores adoptable pets against the user's living space, activity level, and family setup.
- **Adoption Guidance**: 5-step adoption journey explainer, home preparation, and pet-proofing checklists.
- **Emergency First-Aid Triage**: Instant life-saving procedures for bleeding wounds, road accidents/fractures, heatstroke, abandoned neonatal care, and poisoning.
- **24/7 Conversational AI**: Embedded floating widget on all pages + full-screen PawBuddy AI Studio.

### 5. 🏥 Dedicated NGO & Shelter Command Center
- **Adoption Application Review**: Review applicant living conditions, approve or reject applications, and update pet statuses.
- **Rescue Dispatch Center**: Track incoming rescue cases, dispatch rescue vans, and append timestamped treatment notes.
- **Pet Listing Management**: Add, update, and manage adoptable animals with photo uploads.

### 6. 🚀 Future Scope & Extensions
- **GPS-Based Nearby Shelter Map**: Interactive OpenStreetMap locator with real-time distance calculations.
- **Lost & Found Community Noticeboard**: Community board to post and locate missing pets.
- **Online Donations & Medical Fund**: Crowdfunding simulation for emergency surgeries, food supplies, and vaccinations.

---

## 🛠️ Technology Stack
- **Frontend**: HTML5, CSS3 (Custom Responsive Theme + Glassmorphism), JavaScript (Vanilla ES6+), Bootstrap 5, FontAwesome 6, Leaflet.js (OpenStreetMap)
- **Backend**: Python 3.10+, Flask 3.1+, Flask-SQLAlchemy, Werkzeug Security
- **Database**: Relational Database supporting:
  - **SQLite** (`pawconnect.db` for instant zero-configuration local launch)
  - **MySQL** (Full production schema script included in `database/schema.sql`)
- **AI Assistant**: PawBuddy AI Engine (Rule-based triage, compatibility matching, and conversational assistant)

---

## 🚀 Getting Started

### 1. Prerequisites & Dependencies
Install dependencies from `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 2. Initialize and Seed the Database
Populate realistic shelter, pet, and rescue data:
```bash
python seed_data.py
```

### 3. Run the Application
Start the Flask web server:
```bash
python app.py
```
Open your browser and navigate to: **`http://127.0.0.1:5000`**

---

## 🔑 Demo Accounts

| Role | Email | Password | Access Privileges |
|---|---|---|---|
| **Pet Adopter / User** | `user@pawconnect.org` | `user123` | Browse pets, submit adoptions, report rescues, track requests |
| **Shelter / NGO Manager** | `shelter@pawconnect.org` | `shelter123` | Shelter Command Center, approve adoptions, dispatch rescues, list pets |
| **System Administrator** | `admin@pawconnect.org` | `admin123` | Full administrative control |

---

## 🧪 Running Automated Tests
Run the complete unit test suite:
```bash
python test_pawconnect.py
```

---

## 🎯 Objectives & Expected Impact
- **Promote Responsible Adoption**: Remove friction and connect animals directly with verified loving adopters.
- **Rapid Emergency Response**: Minimize response time for injured animals through GPS dispatching and first-aid triage.
- **Transparency & Trust**: Live trackers for every adoption and rescue mission.
- **Quote**: *"Every Paw Deserves a Safe Home." ❤️*
