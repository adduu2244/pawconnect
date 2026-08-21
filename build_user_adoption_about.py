import os

about_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <!-- Main About Banner -->
    <div class=\"hero-card-container p-4 p-md-5 mb-5\">
        <div class=\"row align-items-center\">
            <div class=\"col-lg-8 z-2\">
                <span class=\"hero-badge-pill mb-3\">
                    <i class=\"fas fa-university text-warning\"></i> Amity University Maharashtra, Mumbai
                </span>
                <h1 class=\"display-6 fw-bold text-white mb-2\">About PawConnect Platform</h1>
                <p class=\"lead mb-0 text-white-90\" style=\"font-size: 1.05rem; line-height: 1.6;\">
                    A smart, centralized animal welfare ecosystem integrating intelligent pet matching, rapid emergency rescue reporting, and AI assistance to ensure <em>Every Paw Deserves a Safe Home</em>.
                </p>
            </div>
            <div class=\"col-lg-4 text-center mt-4 mt-lg-0 z-2\">
                <div class=\"fs-1 text-white opacity-75\"><i class=\"fas fa-paw fa-3x\"></i></div>
            </div>
        </div>
    </div>

    <!-- Objectives & Impact -->
    <div class=\"row g-4 mb-5\">
        <div class=\"col-lg-6\">
            <div class=\"card card-custom p-4 h-100 border-top border-4 border-primary\">
                <h4 class=\"fw-bold text-primary mb-3\"><i class=\"fas fa-bullseye me-2\"></i> Core Objectives</h4>
                <ul class=\"d-flex flex-column gap-3 text-secondary small list-unstyled mb-0\">
                    <li><i class=\"fas fa-check-circle text-primary me-2\"></i> <strong>Promote responsible pet adoption:</strong> Ensure adoptable animals find loving, vetted permanent homes.</li>
                    <li><i class=\"fas fa-check-circle text-primary me-2\"></i> <strong>Accelerate emergency rescue reporting:</strong> Streamline dispatch of injured or stranded strays to partner shelters.</li>
                    <li><i class=\"fas fa-check-circle text-primary me-2\"></i> <strong>Leverage AI (PawBuddy):</strong> Provide instant personalized compatibility scoring and medical first-aid triage.</li>
                    <li><i class=\"fas fa-check-circle text-primary me-2\"></i> <strong>Foster community collaboration:</strong> Bridge citizens, animal lovers, veterinarians, and NGOs.</li>
                </ul>
            </div>
        </div>

        <div class=\"col-lg-6\">
            <div class=\"card card-custom p-4 h-100 border-top border-4 border-success\">
                <h4 class=\"fw-bold text-success mb-3\"><i class=\"fas fa-chart-line me-2\"></i> Expected Impact</h4>
                <ul class=\"d-flex flex-column gap-3 text-secondary small list-unstyled mb-0\">
                    <li><i class=\"fas fa-heart text-success me-2\"></i> <strong>Faster response times:</strong> Minimize mortality rates for road accident and severe distress cases.</li>
                    <li><i class=\"fas fa-heart text-success me-2\"></i> <strong>Higher adoption success:</strong> Match pets based on living space, activity routines, and compatibility.</li>
                    <li><i class=\"fas fa-heart text-success me-2\"></i> <strong>Community empowerment:</strong> Educate pet parents on first aid, nutrition, and vaccination.</li>
                </ul>
            </div>
        </div>
    </div>

    <!-- Technology Architecture Grid -->
    <div class=\"card card-custom p-4 p-md-5 mb-5\">
        <h4 class=\"fw-bold text-dark mb-4 text-center\"><i class=\"fas fa-layer-group text-primary me-2\"></i> Technology Stack &amp; Architecture</h4>
        <div class=\"row g-3 text-center\">
            <div class=\"col-6 col-md-3\">
                <div class=\"p-3 bg-subtle rounded-4\">
                    <i class=\"fab fa-html5 fs-1 text-danger mb-2\"></i>
                    <h6 class=\"fw-bold mb-1\">Frontend</h6>
                    <p class=\"small text-muted mb-0\">HTML5, CSS3, JavaScript, Bootstrap 5</p>
                </div>
            </div>
            <div class=\"col-6 col-md-3\">
                <div class=\"p-3 bg-subtle rounded-4\">
                    <i class=\"fab fa-python fs-1 text-primary mb-2\"></i>
                    <h6 class=\"fw-bold mb-1\">Backend</h6>
                    <p class=\"small text-muted mb-0\">Python Flask REST Framework</p>
                </div>
            </div>
            <div class=\"col-6 col-md-3\">
                <div class=\"p-3 bg-subtle rounded-4\">
                    <i class=\"fas fa-database fs-1 text-warning mb-2\"></i>
                    <h6 class=\"fw-bold mb-1\">Database</h6>
                    <p class=\"small text-muted mb-0\">SQLite / MySQL ORM Architecture</p>
                </div>
            </div>
            <div class=\"col-6 col-md-3\">
                <div class=\"p-3 bg-subtle rounded-4\">
                    <i class=\"fas fa-brain fs-1 text-purple mb-2\" style=\"color: var(--violet-ai);\"></i>
                    <h6 class=\"fw-bold mb-1\">AI Assistant</h6>
                    <p class=\"small text-muted mb-0\">PawBuddy Intelligence Engine</p>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

apply_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <div class=\"row justify-content-center\">
        <div class=\"col-lg-8\">
            <div class=\"card card-custom p-4 p-md-5 border-top border-4 border-coral shadow-lg\">
                <div class=\"d-flex align-items-center gap-3 mb-4\">
                    <img src=\"{{ pet.image_url }}\" alt=\"{{ pet.name }}\" style=\"width: 76px; height: 76px; border-radius: 20px; object-fit: cover;\">
                    <div>
                        <span class=\"badge bg-coral-light text-coral-primary fw-bold px-3 py-1 rounded-pill\">Adoption Application</span>
                        <h2 class=\"fw-bold mt-1 mb-0 display-6\">Adopt {{ pet.name }}</h2>
                        <small class=\"text-muted\">{{ pet.breed }} • {{ pet.age_display }} • {{ pet.species }}</small>
                    </div>
                </div>

                <form method=\"POST\" action=\"{{ url_for('apply_adoption', pet_id=pet.id) }}\" class=\"adoption-confetti-form\">
                    <h6 class=\"fw-bold text-dark mb-3\"><i class=\"fas fa-user-circle text-primary me-2\"></i> 1. Applicant Information</h6>
                    <div class=\"row g-3 mb-4\">
                        <div class=\"col-md-6\">
                            <label class=\"form-label fw-bold small text-muted\">Full Name *</label>
                            <input type=\"text\" name=\"applicant_name\" class=\"form-control rounded-3\" required value=\"{{ session.get('user_name', '') }}\" placeholder=\"Your Name\">
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label fw-bold small text-muted\">Contact Phone *</label>
                            <input type=\"tel\" name=\"applicant_phone\" class=\"form-control rounded-3\" required placeholder=\"+91 98765 43210\">
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label fw-bold small text-muted\">Email Address *</label>
                            <input type=\"email\" name=\"applicant_email\" class=\"form-control rounded-3\" required value=\"{{ session.get('user_email', '') }}\" placeholder=\"name@example.com\">
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label fw-bold small text-muted\">Current City *</label>
                            <input type=\"text\" name=\"applicant_city\" class=\"form-control rounded-3\" value=\"Mumbai\" required>
                        </div>
                    </div>

                    <h6 class=\"fw-bold text-dark mb-3\"><i class=\"fas fa-home text-success me-2\"></i> 2. Home &amp; Experience Details</h6>
                    <div class=\"row g-3 mb-4\">
                        <div class=\"col-md-6\">
                            <label class=\"form-label fw-bold small text-muted\">Housing Type *</label>
                            <select name=\"housing_type\" class=\"form-select rounded-3\" required>
                                <option value=\"Apartment / Flat\">Apartment / Flat</option>
                                <option value=\"Independent House\">Independent House with Yard</option>
                                <option value=\"Villa / Farmhouse\">Villa / Farmhouse</option>
                            </select>
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label fw-bold small text-muted\">Prior Pet Ownership Experience *</label>
                            <select name=\"prior_experience\" class=\"form-select rounded-3\" required>
                                <option value=\"First-time pet parent\">First-time pet parent</option>
                                <option value=\"Have owned pets before\">Have owned pets before</option>
                                <option value=\"Currently have other pets\">Currently have other pets</option>
                            </select>
                        </div>
                        <div class=\"col-12\">
                            <label class=\"form-label fw-bold small text-muted\">Why do you want to adopt {{ pet.name }}? *</label>
                            <textarea name=\"message\" class=\"form-control rounded-4\" rows=\"3\" required placeholder=\"Tell the shelter about your family routine, daily care plan, and motivation to adopt...\"></textarea>
                        </div>
                    </div>

                    <div class=\"d-flex justify-content-end gap-2\">
                        <a href=\"{{ url_for('pet_detail', pet_id=pet.id) }}\" class=\"btn btn-outline-custom rounded-pill px-4\">Cancel</a>
                        <button type=\"submit\" class=\"btn btn-coral btn-lg rounded-pill px-5 fw-bold shadow-lg\">
                            <i class=\"fas fa-paper-plane me-2\"></i> Submit Application
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

login_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-5\">
    <div class=\"row justify-content-center\">
        <div class=\"col-md-6 col-lg-5\">
            <div class=\"card card-custom p-4 p-md-5 shadow-lg border-top border-4 border-coral\">
                <div class=\"text-center mb-4\">
                    <div class=\"brand-icon-box mx-auto mb-3\" style=\"width: 52px; height: 52px; font-size: 1.5rem;\">
                        <i class=\"fas fa-paw\"></i>
                    </div>
                    <h3 class=\"fw-bold text-dark\">Welcome Back</h3>
                    <p class=\"text-muted small\">Sign in to track adoptions, rescue reports, and favorites</p>
                </div>

                <form method=\"POST\" action=\"{{ url_for('login') }}\">
                    <div class=\"mb-3\">
                        <label class=\"form-label small fw-bold text-muted\">Email Address</label>
                        <div class=\"input-group\">
                            <span class=\"input-group-text bg-light border-end-0 rounded-start-pill\"><i class=\"fas fa-envelope text-muted\"></i></span>
                            <input type=\"email\" name=\"email\" class=\"form-control border-start-0 rounded-end-pill\" required placeholder=\"adopter@example.com\">
                        </div>
                    </div>

                    <div class=\"mb-4\">
                        <label class=\"form-label small fw-bold text-muted\">Password</label>
                        <div class=\"input-group\">
                            <span class=\"input-group-text bg-light border-end-0 rounded-start-pill\"><i class=\"fas fa-lock text-muted\"></i></span>
                            <input type=\"password\" name=\"password\" class=\"form-control border-start-0 rounded-end-pill\" required placeholder=\"••••••••\">
                        </div>
                    </div>

                    <button type=\"submit\" class=\"btn btn-coral w-100 rounded-pill fw-bold py-2 shadow-sm mb-3\">
                        Sign In
                    </button>

                    <div class=\"text-center small text-muted\">
                        Don't have an account? <a href=\"{{ url_for('register') }}\" class=\"text-primary fw-bold\">Sign Up</a>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

register_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-5\">
    <div class=\"row justify-content-center\">
        <div class=\"col-md-8 col-lg-6\">
            <div class=\"card card-custom p-4 p-md-5 shadow-lg border-top border-4 border-indigo\">
                <div class=\"text-center mb-4\">
                    <div class=\"brand-icon-box mx-auto mb-3\" style=\"background: var(--gradient-indigo); width: 52px; height: 52px; font-size: 1.5rem;\">
                        <i class=\"fas fa-user-plus\"></i>
                    </div>
                    <h3 class=\"fw-bold text-dark\">Join PawConnect</h3>
                    <p class=\"text-muted small\">Create an account to adopt pets, report emergencies, or register as a shelter</p>
                </div>

                <form method=\"POST\" action=\"{{ url_for('register') }}\">
                    <div class=\"row g-3 mb-3\">
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Full Name *</label>
                            <input type=\"text\" name=\"name\" class=\"form-control rounded-3\" required placeholder=\"Aditi Sharma\">
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label fw-bold small text-muted\">Account Type *</label>
                            <select name=\"role\" class=\"form-select rounded-3\" required>
                                <option value=\"user\" selected>Pet Adopter / Citizen</option>
                                <option value=\"shelter\">Animal Shelter / NGO</option>
                            </select>
                        </div>
                    </div>

                    <div class=\"mb-3\">
                        <label class=\"form-label small fw-bold text-muted\">Email Address *</label>
                        <input type=\"email\" name=\"email\" class=\"form-control rounded-3\" required placeholder=\"name@example.com\">
                    </div>

                    <div class=\"mb-3\">
                        <label class=\"form-label small fw-bold text-muted\">Password *</label>
                        <input type=\"password\" name=\"password\" class=\"form-control rounded-3\" required placeholder=\"At least 6 characters\">
                    </div>

                    <div class=\"row g-3 mb-4\">
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Phone Number</label>
                            <input type=\"tel\" name=\"phone\" class=\"form-control rounded-3\" placeholder=\"+91 98765 43210\">
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">City</label>
                            <input type=\"text\" name=\"city\" class=\"form-control rounded-3\" value=\"Mumbai\">
                        </div>
                    </div>

                    <button type=\"submit\" class=\"btn btn-indigo w-100 rounded-pill fw-bold py-2 shadow-sm mb-3\">
                        Create Account
                    </button>

                    <div class=\"text-center small text-muted\">
                        Already have an account? <a href=\"{{ url_for('login') }}\" class=\"text-primary fw-bold\">Sign In</a>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

profile_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <div class=\"row g-4\">
        <!-- Profile Sidebar -->
        <div class=\"col-lg-4\">
            <div class=\"card card-custom p-4 text-center\">
                <div class=\"bg-primary text-white rounded-circle d-inline-flex align-items-center justify-content-center mb-3\" style=\"width: 80px; height: 80px; font-size: 2.2rem;\">
                    <i class=\"fas fa-user\"></i>
                </div>
                <h4 class=\"fw-bold mb-1\">{{ user.name }}</h4>
                <p class=\"text-muted small mb-2\">{{ user.email }}</p>
                <span class=\"badge bg-indigo-light text-indigo-dark rounded-pill px-3 py-1 text-uppercase\">{{ user.role }}</span>
                <hr class=\"my-3\">
                <div class=\"text-start small text-muted d-flex flex-column gap-2\">
                    <div><i class=\"fas fa-phone text-success me-2\"></i> {{ user.phone or 'Not provided' }}</div>
                    <div><i class=\"fas fa-map-marker-alt text-danger me-2\"></i> {{ user.city }}, Maharashtra</div>
                </div>
            </div>
        </div>

        <!-- Adoption & Rescue History -->
        <div class=\"col-lg-8\">
            <!-- Adoption Applications -->
            <div class=\"card card-custom p-4 mb-4\">
                <h5 class=\"fw-bold text-dark mb-3\"><i class=\"fas fa-heart text-coral-primary me-2\"></i> My Adoption Applications</h5>
                {% if adoptions %}
                    <div class=\"d-flex flex-column gap-3\">
                        {% for a in adoptions %}
                            <div class=\"p-3 bg-subtle rounded-4 border d-flex justify-content-between align-items-center\">
                                <div>
                                    <h6 class=\"fw-bold mb-1 text-dark\">Application for Pet #{{ a.pet_id }}</h6>
                                    <small class=\"text-muted\">Submitted on {{ a.created_at.strftime('%d %b %Y') }}</small>
                                </div>
                                <span class=\"badge bg-warning text-dark px-3 py-2 rounded-pill text-uppercase\">{{ a.status }}</span>
                            </div>
                        {% endfor %}
                    </div>
                {% else %}
                    <p class=\"text-muted small mb-0\">You haven't submitted any adoption applications yet. <a href=\"{{ url_for('browse_pets') }}\">Browse available pets!</a></p>
                {% endif %}
            </div>

            <!-- Rescue Reports -->
            <div class=\"card card-custom p-4\">
                <h5 class=\"fw-bold text-dark mb-3\"><i class=\"fas fa-ambulance text-danger me-2\"></i> My Reported Rescues</h5>
                {% if rescues %}
                    <div class=\"d-flex flex-column gap-3\">
                        {% for r in rescues %}
                            <div class=\"p-3 bg-subtle rounded-4 border d-flex justify-content-between align-items-center\">
                                <div>
                                    <h6 class=\"fw-bold mb-1 text-dark\">{{ r.animal_type }} ({{ r.report_type }})</h6>
                                    <small class=\"text-muted\">{{ r.location_address }}, {{ r.landmark }}</small>
                                </div>
                                <a href=\"{{ url_for('track_rescue_status', report_id=r.id) }}\" class=\"btn btn-sm btn-outline-danger rounded-pill px-3\">Track Status</a>
                            </div>
                        {% endfor %}
                    </div>
                {% else %}
                    <p class=\"text-muted small mb-0\">No emergency rescue reports submitted. <a href=\"{{ url_for('report_rescue') }}\">Report an animal in distress.</a></p>
                {% endif %}
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

with open('templates/about.html', 'w', encoding='utf-8') as f:
    f.write(about_html)

with open('templates/adoption/apply.html', 'w', encoding='utf-8') as f:
    f.write(apply_html)

with open('templates/user/login.html', 'w', encoding='utf-8') as f:
    f.write(login_html)

with open('templates/user/register.html', 'w', encoding='utf-8') as f:
    f.write(register_html)

with open('templates/user/profile.html', 'w', encoding='utf-8') as f:
    f.write(profile_html)

print('Updated about, apply, login, register, profile templates successfully!')
