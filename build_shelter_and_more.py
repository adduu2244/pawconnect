import os

dashboard_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <!-- Dashboard Header -->
    <div class=\"d-flex flex-column flex-md-row justify-content-between align-items-md-center gap-3 mb-4\">
        <div>
            <span class=\"badge bg-emerald-light text-emerald-primary fw-bold px-3 py-1 rounded-pill\">Shelter Command Center</span>
            <h2 class=\"fw-bold mt-1 mb-0 display-6\">{{ shelter.name if shelter else 'Partner Shelter' }}</h2>
            <p class=\"text-muted small\">Manage assigned emergency rescue dispatches and adoption applications</p>
        </div>
        <div class=\"d-flex gap-2\">
            <a href=\"{{ url_for('add_pet') }}\" class=\"btn btn-coral rounded-pill fw-bold shadow-sm\">
                <i class=\"fas fa-plus me-1\"></i> List New Pet
            </a>
        </div>
    </div>

    <!-- Quick Stats -->
    <div class=\"row g-3 mb-4\">
        <div class=\"col-6 col-md-3\">
            <div class=\"card card-custom p-3 text-center border-top border-4 border-danger\">
                <h3 class=\"fw-bold text-danger mb-0\">{{ active_rescues|length }}</h3>
                <small class=\"text-muted\">Assigned Rescues</small>
            </div>
        </div>
        <div class=\"col-6 col-md-3\">
            <div class=\"card card-custom p-3 text-center border-top border-4 border-coral\">
                <h3 class=\"fw-bold text-coral-primary mb-0\">{{ pending_adoptions|length }}</h3>
                <small class=\"text-muted\">Pending Adoptions</small>
            </div>
        </div>
        <div class=\"col-6 col-md-3\">
            <div class=\"card card-custom p-3 text-center border-top border-4 border-primary\">
                <h3 class=\"fw-bold text-primary mb-0\">{{ shelter_pets|length }}</h3>
                <small class=\"text-muted\">Listed Pets</small>
            </div>
        </div>
        <div class=\"col-6 col-md-3\">
            <div class=\"card card-custom p-3 text-center border-top border-4 border-success\">
                <h3 class=\"fw-bold text-success mb-0\">{{ shelter.current_occupancy if shelter else '12' }}/{{ shelter.capacity if shelter else '25' }}</h3>
                <small class=\"text-muted\">Shelter Occupancy</small>
            </div>
        </div>
    </div>

    <!-- Active Rescue Missions -->
    <div class=\"card card-custom p-4 mb-4\">
        <h5 class=\"fw-bold text-dark mb-3\"><i class=\"fas fa-ambulance text-danger me-2\"></i> Active Rescue Cases &amp; Dispatches</h5>
        {% if active_rescues %}
            <div class=\"table-responsive\">
                <table class=\"table align-middle table-hover small\">
                    <thead class=\"table-light\">
                        <tr>
                            <th>Case #</th>
                            <th>Animal &amp; Type</th>
                            <th>Urgency</th>
                            <th>Incident Location &amp; Landmark</th>
                            <th>Reported By</th>
                            <th>Status</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for r in active_rescues %}
                            <tr>
                                <td><strong>#{{ r.id }}</strong></td>
                                <td>{{ r.animal_type }} ({{ r.report_type }})</td>
                                <td><span class=\"badge bg-danger\">{{ r.urgency|upper }}</span></td>
                                <td>{{ r.location_address }}, {{ r.landmark }}</td>
                                <td>{{ r.reporter_name }} ({{ r.reporter_phone }})</td>
                                <td><span class=\"badge bg-warning text-dark text-uppercase\">{{ r.status }}</span></td>
                                <td>
                                    <a href=\"{{ url_for('shelter_rescue_detail', report_id=r.id) }}\" class=\"btn btn-sm btn-outline-primary rounded-pill px-3\">Update Status</a>
                                </td>
                            </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
        {% else %}
            <p class=\"text-muted small mb-0\">No active emergency rescue cases assigned currently.</p>
        {% endif %}
    </div>

    <!-- Adoption Requests -->
    <div class=\"card card-custom p-4\">
        <h5 class=\"fw-bold text-dark mb-3\"><i class=\"fas fa-heart text-coral-primary me-2\"></i> Pending Adoption Applications</h5>
        {% if pending_adoptions %}
            <div class=\"table-responsive\">
                <table class=\"table align-middle table-hover small\">
                    <thead class=\"table-light\">
                        <tr>
                            <th>App #</th>
                            <th>Pet</th>
                            <th>Applicant</th>
                            <th>Contact</th>
                            <th>Housing</th>
                            <th>Status</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for a in pending_adoptions %}
                            <tr>
                                <td><strong>#{{ a.id }}</strong></td>
                                <td>Pet #{{ a.pet_id }}</td>
                                <td>{{ a.applicant_name }}</td>
                                <td>{{ a.applicant_phone }}</td>
                                <td>{{ a.housing_type }}</td>
                                <td><span class=\"badge bg-info text-uppercase\">{{ a.status }}</span></td>
                                <td>
                                    <form method=\"POST\" action=\"{{ url_for('update_adoption_status', request_id=a.id) }}\" class=\"d-flex gap-1\">
                                        <button name=\"status\" value=\"approved\" class=\"btn btn-sm btn-success rounded-pill px-2\">Approve</button>
                                        <button name=\"status\" value=\"rejected\" class=\"btn btn-sm btn-outline-danger rounded-pill px-2\">Reject</button>
                                    </form>
                                </td>
                            </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
        {% else %}
            <p class=\"text-muted small mb-0\">No pending adoption applications.</p>
        {% endif %}
    </div>
</div>
{% endblock %}
"""

add_pet_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <div class=\"row justify-content-center\">
        <div class=\"col-lg-8\">
            <div class=\"card card-custom p-4 p-md-5 border-top border-4 border-coral shadow-lg\">
                <div class=\"d-flex align-items-center justify-content-between mb-4\">
                    <div>
                        <span class=\"badge bg-coral-light text-coral-primary fw-bold px-3 py-1 rounded-pill\">Shelter Listing</span>
                        <h2 class=\"fw-bold mt-1 mb-0 display-6\">List a Pet for Adoption</h2>
                        <p class=\"text-muted small mb-0\">Add full companion profile with photos and verified medical background</p>
                    </div>
                    <div class=\"fs-1 gradient-text-coral\"><i class=\"fas fa-plus-circle\"></i></div>
                </div>

                <form method=\"POST\" action=\"{{ url_for('add_pet') }}\" enctype=\"multipart/form-data\">
                    <div class=\"row g-3 mb-3\">
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Pet Name *</label>
                            <input type=\"text\" name=\"name\" class=\"form-control rounded-3\" required placeholder=\"e.g. Simba, Bella, Bruno\">
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Species *</label>
                            <select name=\"species\" class=\"form-select rounded-3\" required>
                                <option value=\"Dog\">🐶 Dog</option>
                                <option value=\"Cat\">🐱 Cat</option>
                                <option value=\"Rabbit\">🐰 Rabbit</option>
                                <option value=\"Bird\">🦜 Bird</option>
                                <option value=\"Other\">🐾 Other</option>
                            </select>
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Breed *</label>
                            <input type=\"text\" name=\"breed\" class=\"form-control rounded-3\" required placeholder=\"e.g. Golden Retriever, Indie, Persian\">
                        </div>
                        <div class=\"col-md-3\">
                            <label class=\"form-label small fw-bold text-muted\">Age (Years) *</label>
                            <input type=\"number\" name=\"age\" class=\"form-control rounded-3\" step=\"0.5\" min=\"0.1\" max=\"20\" value=\"1.5\" required>
                        </div>
                        <div class=\"col-md-3\">
                            <label class=\"form-label small fw-bold text-muted\">Gender *</label>
                            <select name=\"gender\" class=\"form-select rounded-3\" required>
                                <option value=\"Male\">Male</option>
                                <option value=\"Female\">Female</option>
                            </select>
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Size Category *</label>
                            <select name=\"size\" class=\"form-select rounded-3\" required>
                                <option value=\"Small\">Small (Under 10 kg)</option>
                                <option value=\"Medium\" selected>Medium (10 - 25 kg)</option>
                                <option value=\"Large\">Large (25+ kg)</option>
                            </select>
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Vaccination Status *</label>
                            <select name=\"vaccination_status\" class=\"form-select rounded-3\" required>
                                <option value=\"Fully Vaccinated\" selected>Fully Vaccinated</option>
                                <option value=\"Partially Vaccinated\">Partially Vaccinated</option>
                                <option value=\"Due for Booster\">Due for Booster</option>
                            </select>
                        </div>
                        <div class=\"col-12\">
                            <label class=\"form-label small fw-bold text-muted\">Pet Photo</label>
                            <input type=\"file\" name=\"pet_image_file\" class=\"form-control rounded-3 mb-2\">
                            <input type=\"url\" name=\"image_url\" class=\"form-control rounded-3\" placeholder=\"Or direct image URL\">
                        </div>
                        <div class=\"col-12\">
                            <label class=\"form-label small fw-bold text-muted\">Bio, Story &amp; Temperament *</label>
                            <textarea name=\"description\" class=\"form-control rounded-4\" rows=\"4\" required placeholder=\"Describe the pet's energy level, friendliness with kids, training history...\"></textarea>
                        </div>
                    </div>

                    <div class=\"d-flex justify-content-end gap-2\">
                        <a href=\"{{ url_for('shelter_dashboard') }}\" class=\"btn btn-outline-custom rounded-pill px-4\">Cancel</a>
                        <button type=\"submit\" class=\"btn btn-coral btn-lg rounded-pill px-5 fw-bold shadow-lg\">
                            <i class=\"fas fa-check me-1\"></i> Publish Pet Listing
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

donate_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <div class=\"row justify-content-center\">
        <div class=\"col-lg-8\">
            <div class=\"card card-custom p-4 p-md-5 border-top border-4 border-coral shadow-lg text-center\">
                <div class=\"fs-1 gradient-text-coral mb-2\"><i class=\"fas fa-hand-holding-heart\"></i></div>
                <span class=\"badge bg-coral-light text-coral-primary fw-bold px-3 py-1 rounded-pill mb-2\">Support Animal Rescue</span>
                <h2 class=\"fw-bold display-6 mb-2\">Online Donations &amp; Medical Sponsorship</h2>
                <p class=\"text-muted small mb-4\">Every contribution directly funds emergency trauma surgeries, vaccinations, and nutrition for sheltered animals.</p>

                <form method=\"POST\" action=\"{{ url_for('donate_page') }}\" class=\"adoption-confetti-form text-start\">
                    <div class=\"row g-3 mb-4\">
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Donor Name *</label>
                            <input type=\"text\" name=\"donor_name\" class=\"form-control rounded-3\" required value=\"{{ session.get('user_name', '') }}\" placeholder=\"Full Name\">
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Email Address *</label>
                            <input type=\"email\" name=\"donor_email\" class=\"form-control rounded-3\" required value=\"{{ session.get('user_email', '') }}\" placeholder=\"email@domain.com\">
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Donation Amount (INR) *</label>
                            <input type=\"number\" name=\"amount\" class=\"form-control rounded-3\" min=\"100\" step=\"50\" value=\"500\" required>
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Target Cause *</label>
                            <select name=\"cause\" class=\"form-select rounded-3\">
                                <option value=\"Emergency Medical &amp; Surgeries\">Emergency Medical &amp; Surgeries</option>
                                <option value=\"Puppy &amp; Kitten Milk &amp; Nutrition\">Puppy &amp; Kitten Milk &amp; Nutrition</option>
                                <option value=\"Shelter Infrastructure &amp; Beds\">Shelter Infrastructure &amp; Beds</option>
                            </select>
                        </div>
                    </div>

                    <button type=\"submit\" class=\"btn btn-coral btn-lg w-100 rounded-pill fw-bold shadow-lg py-3\">
                        <i class=\"fas fa-heart me-2\"></i> Complete Donation &amp; Support Paws
                    </button>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

with open('templates/shelter/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(dashboard_html)

with open('templates/pets/add_pet.html', 'w', encoding='utf-8') as f:
    f.write(add_pet_html)

with open('templates/future_scope/donate.html', 'w', encoding='utf-8') as f:
    f.write(donate_html)

print('Updated dashboard, add_pet, donate templates successfully!')
