# 🐾 PawConnect — Full-Stack Pet Adoption & Rescue Platform
> **"Adopt. Care. Connect."**  
> *A better life for every paw. Every Paw Deserves Love. Every Life Matters. ♡*

---

## 🌟 1. Project Description
**PawConnect** is a full-stack, user-focused web application designed exclusively for pet lovers and compassionate citizens to discover adoptable pets, submit and track digital adoption applications, report animals in distress, post on the community Lost & Found noticeboard, and discover nearby animal shelters and veterinary clinics.

The platform is built with a soft cream & forest teal visual identity, clean responsive cards, dynamic search and filtering, and secure SQL relational storage.

---

## 🏗️ 2. Key Features

### 🐶 Pet Adoption Module
- **Live Search & Multi-Criteria Filtering**: Filter by Species (Dogs, Cats, Rabbits, Birds, Others), Breed, Gender, Size, Vaccination, and Availability.
- **Detailed Pet Profiles**: Full health records, verified vaccination status, energy level, temperament with kids and other pets, and location.
- **Digital Adoption Application**: Form generating a unique Request ID (`#REQ-0001`), validating applicant home environment, and storing the request securely.

### 📋 Real-Time Request Tracker ("My Requests")
- Private user tracking dashboard with color-coded status badges:
  - 🟡 **Pending**: Application under initial review.
  - 🟢 **Approved**: Verified & ready for meet-and-greet.
  - 🔴 **Rejected**: Alternative companion recommended.

### 🐾 Lost & Found Pets Noticeboard
- Report lost pets or found stray animals with photo upload, last seen location, date, and description.
- Filter by *Lost Pets*, *Found Pets*, and *Species* with instant direct contact phone buttons.

### 🚨 Report an Animal in Distress
- User-facing emergency incident reporting for injured, abandoned, or endangered stray animals.
- Direct photo upload and location landmark recording with an instant confirmation response.

### 📍 Nearby Shelters & Clinics Discovery
- Interactive directory of verified animal shelters, veterinary clinics, and 24/7 emergency pet hospitals.
- Address, phone, operating hours, and Google Maps directions.

### 👤 User Profile & Statistics
- User profile management with editable name, phone, address, and secure password updates.
- Quick statistics widget tracking adoption requests, lost reports, found notices, and animal distress reports.

---

## 🛠️ 3. Technology Stack

- **Frontend**: HTML5, CSS3, Vanilla JavaScript, Bootstrap 5.3, Font Awesome 6
- **Backend**: Python 3.10+, Flask 3.1, Jinja2 Templates, Werkzeug Security (Password Hashing)
- **Database**: Relational SQL Database using SQLite (`pawconnect.db`) with SQLAlchemy ORM (compatible with MySQL)

---

## 📂 4. Folder Structure

```
pawconnect/
├── app.py                      # Flask App Initialization & Blueprint Registration
├── config.py                   # App Configuration & SQLite URI
├── models.py                   # SQLAlchemy Models (Users, Pets, AdoptionRequests, LostFoundPets, AnimalReports, NearbyPlaces)
├── requirements.txt            # Python Dependencies
├── seed_data.py                # Database Seeder (15 Unique Pets, 6 Nearby Places, Sample Data)
├── test_pawconnect.py          # Automated Test Suite (100% Test Pass Rate)
├── README.md                   # Complete Documentation
├── routes/
│   ├── __init__.py             # Login required decorator
│   ├── auth_routes.py          # /login, /register, /logout
│   ├── pet_routes.py           # /adopt, /pets/<id>, /api/pets/filter
│   ├── adoption_routes.py      # /adopt/apply/<id>, /requests, /requests/<id>
│   ├── lost_found_routes.py    # /lost-found, /lost-found/report
│   ├── report_routes.py        # /report-animal
│   ├── nearby_routes.py        # /nearby
│   └── profile_routes.py       # /profile, /profile/edit, /profile/password
├── services/
│   ├── __init__.py
│   ├── pet_service.py          # Pet query and filtering logic
│   └── adoption_service.py     # Adoption request creation and retrieval
├── templates/
│   ├── base.html               # Main base layout with navbar and footer
│   ├── index.html              # Landing page (Hero, Featured Pets, How It Works, Why Us, Final CTA)
│   ├── login.html              # User login
│   ├── register.html           # User registration
│   ├── adopt.html              # Pet search & dynamic JavaScript filtering
│   ├── pet_details.html        # Pet profile and health card
│   ├── adoption_form.html      # Adoption application form
│   ├── requests.html           # "My Requests" live status tracker
│   ├── lost_found.html         # Lost & Found community noticeboard + Report modals
│   ├── report_animal.html      # User animal rescue reporting form
│   ├── nearby.html             # Nearby Shelters & Clinics discovery directory
│   └── profile.html            # User profile management & quick stats
└── static/
    ├── css/
    │   └── style.css           # Soft cream (#FAF7F2), Forest Teal (#1E5D57), Coral (#F28E79)
    ├── js/
    │   ├── main.js             # General UI interactivity & toasts
    │   ├── filters.js          # Dynamic live pet search & filter chips
    │   ├── adoption.js         # Adoption form validation
    │   └── lost_found.js       # File size validation and noticeboard interactivity
    └── images/
```

---

## 🚀 5. How to Run the Project

### Step 1: Clone or Navigate to the Directory
```bash
cd C:\Users\Aditi\.gemini\antigravity\scratch\pawconnect
```

### Step 2: Create and Activate Virtual Environment (Optional)
```bash
python -m venv venv
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Seed Database with Realistic Dataset
```bash
python seed_data.py
```

### Step 5: Start the Flask Application
```bash
python app.py
```

Open your browser and navigate to: **`http://127.0.0.1:5000`**

---

## 🔑 6. Test Login Credentials

| Role | Email | Password |
|---|---|---|
| **Demo Pet Lover User** | `user@pawconnect.org` | `user123` |
| **Secondary User** | `rahul@example.com` | `rahul123` |

---

## 🧪 7. Running Automated Tests
To run the complete test suite verifying all routes, database models, and user journeys:
```bash
python test_pawconnect.py
```
