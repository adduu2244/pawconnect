import os

browse_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <!-- Header Banner -->
    <div class=\"d-flex flex-column flex-md-row justify-content-between align-items-md-center gap-3 mb-4\">
        <div>
            <span class=\"badge bg-coral-light text-coral-primary fw-bold px-3 py-1 rounded-pill\">Explore Companions</span>
            <h2 class=\"fw-bold mt-1 mb-0 display-6\">Browse Loving Pets Ready For Adoption</h2>
            <p class=\"text-muted small\">Find verified dogs, cats, rabbits, and birds cared for by certified shelter partners</p>
        </div>
        <a href=\"{{ url_for('pawbuddy_studio') }}\" class=\"btn btn-hero-ai rounded-pill fw-bold\">
            <i class=\"fas fa-magic me-1\"></i> Take AI Matchmaker Quiz
        </a>
    </div>

    <!-- Filter Bar & Grid -->
    <div class=\"row g-4\">
        <!-- Left Filter Panel -->
        <div class=\"col-lg-3\">
            <div class=\"card card-custom p-4 sticky-top\" style=\"top: 90px; z-index: 10;\">
                <div class=\"d-flex justify-content-between align-items-center mb-3\">
                    <h6 class=\"fw-bold mb-0 text-dark\"><i class=\"fas fa-sliders-h text-primary me-2\"></i> Filters</h6>
                    <a href=\"{{ url_for('browse_pets') }}\" class=\"small text-danger text-decoration-none fw-bold\">Reset All</a>
                </div>

                <form method=\"GET\" action=\"{{ url_for('browse_pets') }}\" id=\"pet-filter-form\">
                    <!-- Keyword Search -->
                    <div class=\"mb-3\">
                        <label class=\"form-label small fw-bold text-muted\">Keyword Search</label>
                        <div class=\"input-group\">
                            <input type=\"text\" name=\"q\" class=\"form-control rounded-start-pill\" placeholder=\"Name, breed...\" value=\"{{ request.args.get('q', '') }}\">
                            <button class=\"btn btn-coral rounded-end-pill\" type=\"submit\"><i class=\"fas fa-search\"></i></button>
                        </div>
                    </div>

                    <!-- Species -->
                    <div class=\"mb-3\">
                        <label class=\"form-label small fw-bold text-muted\">Species</label>
                        <select name=\"species\" class=\"form-select rounded-3\" onchange=\"this.form.submit()\">
                            <option value=\"\">All Species</option>
                            <option value=\"Dog\" {% if request.args.get('species') == 'Dog' %}selected{% endif %}>🐶 Dogs</option>
                            <option value=\"Cat\" {% if request.args.get('species') == 'Cat' %}selected{% endif %}>🐱 Cats</option>
                            <option value=\"Rabbit\" {% if request.args.get('species') == 'Rabbit' %}selected{% endif %}>🐰 Rabbits</option>
                            <option value=\"Bird\" {% if request.args.get('species') == 'Bird' %}selected{% endif %}>🦜 Birds</option>
                        </select>
                    </div>

                    <!-- Gender -->
                    <div class=\"mb-3\">
                        <label class=\"form-label small fw-bold text-muted\">Gender</label>
                        <select name=\"gender\" class=\"form-select rounded-3\" onchange=\"this.form.submit()\">
                            <option value=\"\">Any Gender</option>
                            <option value=\"Male\" {% if request.args.get('gender') == 'Male' %}selected{% endif %}>Male</option>
                            <option value=\"Female\" {% if request.args.get('gender') == 'Female' %}selected{% endif %}>Female</option>
                        </select>
                    </div>

                    <!-- Size -->
                    <div class=\"mb-3\">
                        <label class=\"form-label small fw-bold text-muted\">Size</label>
                        <select name=\"size\" class=\"form-select rounded-3\" onchange=\"this.form.submit()\">
                            <option value=\"\">Any Size</option>
                            <option value=\"Small\" {% if request.args.get('size') == 'Small' %}selected{% endif %}>Small (Under 10 kg)</option>
                            <option value=\"Medium\" {% if request.args.get('size') == 'Medium' %}selected{% endif %}>Medium (10 - 25 kg)</option>
                            <option value=\"Large\" {% if request.args.get('size') == 'Large' %}selected{% endif %}>Large (25+ kg)</option>
                        </select>
                    </div>

                    <!-- Vaccination Status -->
                    <div class=\"mb-3\">
                        <label class=\"form-label small fw-bold text-muted\">Vaccination</label>
                        <select name=\"vaccination\" class=\"form-select rounded-3\" onchange=\"this.form.submit()\">
                            <option value=\"\">Any Status</option>
                            <option value=\"Fully Vaccinated\" {% if request.args.get('vaccination') == 'Fully Vaccinated' %}selected{% endif %}>Fully Vaccinated</option>
                            <option value=\"Partially Vaccinated\" {% if request.args.get('vaccination') == 'Partially Vaccinated' %}selected{% endif %}>Partially Vaccinated</option>
                        </select>
                    </div>

                    <button type=\"submit\" class=\"btn btn-coral w-100 rounded-pill fw-bold mt-2 shadow-sm\">
                        <i class=\"fas fa-filter me-1\"></i> Apply Filters
                    </button>
                </form>
            </div>
        </div>

        <!-- Right Pet Grid -->
        <div class=\"col-lg-9\">
            <div class=\"d-flex justify-content-between align-items-center mb-3\">
                <span class=\"text-muted small\">Showing <strong>{{ pets|length }}</strong> available companions</span>
            </div>

            {% if pets %}
                <div class=\"row g-4\">
                    {% for pet in pets %}
                        <div class=\"col-md-6 col-xl-4\">
                            <div class=\"pet-card-modern\">
                                <div class=\"pet-img-wrap\">
                                    <img src=\"{{ pet.image_url }}\" alt=\"{{ pet.name }}\">
                                    <span class=\"pet-tag-species\">{{ pet.species }}</span>
                                    <span class=\"pet-tag-status status-{{ pet.status }}\">{{ pet.status }}</span>
                                    <button class=\"btn-wishlist\" type=\"button\" title=\"Save to wishlist\"><i class=\"fas fa-heart\"></i></button>
                                </div>
                                <div class=\"pet-card-body\">
                                    <div class=\"d-flex justify-content-between align-items-start mb-1\">
                                        <h5 class=\"pet-name-title mb-0\">{{ pet.name }}</h5>
                                        <span class=\"badge bg-light text-dark border small\">{{ pet.gender }}</span>
                                    </div>
                                    <div class=\"pet-meta-row\">
                                        <span>{{ pet.breed }}</span>
                                        <span>•</span>
                                        <span>{{ pet.age_display }}</span>
                                    </div>
                                    <div class=\"d-flex gap-1 flex-wrap mb-2\">
                                        <span class=\"pet-pill-badge pill-size\">{{ pet.size }}</span>
                                        <span class=\"pet-pill-badge pill-vaccinated\"><i class=\"fas fa-shield-alt me-1\"></i> {{ pet.vaccination_status }}</span>
                                    </div>
                                    <p class=\"small text-muted mb-3\">
                                        {{ pet.description[:90] }}...
                                    </p>
                                    <div class=\"mt-auto d-flex gap-2\">
                                        <a href=\"{{ url_for('pet_detail', pet_id=pet.id) }}\" class=\"btn btn-indigo btn-sm rounded-pill flex-grow-1 fw-bold\">View Profile</a>
                                        <a href=\"{{ url_for('apply_adoption', pet_id=pet.id) }}\" class=\"btn btn-coral btn-sm rounded-pill px-3 fw-bold\">Adopt</a>
                                    </div>
                                </div>
                            </div>
                        </div>
                    {% endfor %}
                </div>
            {% else %}
                <div class=\"card card-custom p-5 text-center\">
                    <div class=\"fs-1 text-muted mb-3\"><i class=\"fas fa-search\"></i></div>
                    <h4 class=\"fw-bold\">No Companions Matched Your Filters</h4>
                    <p class=\"text-muted small\">Try adjusting species, gender, or keyword settings.</p>
                    <div>
                        <a href=\"{{ url_for('browse_pets') }}\" class=\"btn btn-coral rounded-pill px-4 fw-bold\">Reset All Filters</a>
                    </div>
                </div>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}
"""

detail_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <!-- Breadcrumb -->
    <nav aria-label=\"breadcrumb\" class=\"mb-3\">
        <ol class=\"breadcrumb small\">
            <li class=\"breadcrumb-item\"><a href=\"{{ url_for('index') }}\">Home</a></li>
            <li class=\"breadcrumb-item\"><a href=\"{{ url_for('browse_pets') }}\">Browse Pets</a></li>
            <li class=\"breadcrumb-item active\" aria-current=\"page\">{{ pet.name }}</li>
        </ol>
    </nav>

    <div class=\"row g-4\">
        <!-- Left Visual & Identity -->
        <div class=\"col-lg-6\">
            <div class=\"card card-custom p-3 overflow-hidden\">
                <div class=\"position-relative rounded-4 overflow-hidden mb-3\" style=\"height: 420px;\">
                    <img src=\"{{ pet.image_url }}\" alt=\"{{ pet.name }}\" class=\"w-100 h-100 object-fit-cover\">
                    <span class=\"pet-tag-species\">{{ pet.species }}</span>
                    <span class=\"pet-tag-status status-{{ pet.status }}\">{{ pet.status }}</span>
                    <button class=\"btn-wishlist\" type=\"button\" title=\"Save to wishlist\"><i class=\"fas fa-heart\"></i></button>
                </div>

                <!-- Quick Attribute Grid -->
                <div class=\"row g-2 text-center\">
                    <div class=\"col-4\">
                        <div class=\"p-3 bg-subtle rounded-4\">
                            <small class=\"text-muted d-block\">Breed</small>
                            <strong class=\"small text-dark\">{{ pet.breed }}</strong>
                        </div>
                    </div>
                    <div class=\"col-4\">
                        <div class=\"p-3 bg-subtle rounded-4\">
                            <small class=\"text-muted d-block\">Age</small>
                            <strong class=\"small text-dark\">{{ pet.age_display }}</strong>
                        </div>
                    </div>
                    <div class=\"col-4\">
                        <div class=\"p-3 bg-subtle rounded-4\">
                            <small class=\"text-muted d-block\">Gender</small>
                            <strong class=\"small text-dark\">{{ pet.gender }}</strong>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Right Pet Story & Application -->
        <div class=\"col-lg-6\">
            <div class=\"card card-custom p-4 p-md-5 h-100 d-flex flex-column\">
                <div class=\"d-flex justify-content-between align-items-start mb-3\">
                    <div>
                        <span class=\"badge bg-emerald-light text-emerald-primary fw-bold px-3 py-1 rounded-pill\">Verified for Adoption</span>
                        <h1 class=\"fw-bold mt-2 mb-1 display-6\">{{ pet.name }}</h1>
                        <p class=\"text-muted small\"><i class=\"fas fa-map-marker-alt text-danger me-1\"></i> Shelter Location: {{ shelter.city if shelter else 'Mumbai' }}, Maharashtra</p>
                    </div>
                    <div class=\"fs-2 gradient-text-coral\"><i class=\"fas fa-paw\"></i></div>
                </div>

                <!-- About Story -->
                <div class=\"mb-4\">
                    <h6 class=\"fw-bold text-dark mb-2\"><i class=\"fas fa-book-open text-primary me-2\"></i> Story &amp; Personality</h6>
                    <p class=\"text-secondary small leading-relaxed\">
                        {{ pet.description }}
                    </p>
                </div>

                <!-- Health & Medical Details -->
                <div class=\"mb-4 p-3 bg-subtle rounded-4 border\">
                    <h6 class=\"fw-bold text-dark mb-3\"><i class=\"fas fa-notes-medical text-success me-2\"></i> Health &amp; Medical Passport</h6>
                    <div class=\"row g-2 small\">
                        <div class=\"col-sm-6\">
                            <i class=\"fas fa-syringe text-success me-2\"></i>
                            <strong>Vaccination:</strong> {{ pet.vaccination_status }}
                        </div>
                        <div class=\"col-sm-6\">
                            <i class=\"fas fa-check-circle text-primary me-2\"></i>
                            <strong>Neutered / Spayed:</strong> Yes
                        </div>
                        <div class=\"col-sm-6\">
                            <i class=\"fas fa-microchip text-warning me-2\"></i>
                            <strong>Microchipped:</strong> Yes
                        </div>
                        <div class=\"col-sm-6\">
                            <i class=\"fas fa-shield-alt text-info me-2\"></i>
                            <strong>Dewormed:</strong> Up to date
                        </div>
                    </div>
                </div>

                <!-- Shelter Contact Card (No map needed, clean card) -->
                {% if shelter %}
                <div class=\"mb-4 p-3 border rounded-4 bg-white\">
                    <div class=\"d-flex justify-content-between align-items-center mb-2\">
                        <div>
                            <span class=\"badge bg-success-subtle text-success small rounded-pill\">Shelter Guardian</span>
                            <h6 class=\"fw-bold mb-0 text-dark mt-1\">{{ shelter.name }}</h6>
                        </div>
                        <a href=\"tel:{{ shelter.phone }}\" class=\"btn btn-sm btn-outline-success rounded-pill px-3\"><i class=\"fas fa-phone-alt me-1\"></i> Call</a>
                    </div>
                    <p class=\"small text-muted mb-0\"><i class=\"fas fa-map-pin text-danger me-1\"></i> {{ shelter.address }}, {{ shelter.city }}</p>
                </div>
                {% endif %}

                <!-- Action Button Trigger -->
                <div class=\"mt-auto d-flex gap-3\">
                    <a href=\"{{ url_for('apply_adoption', pet_id=pet.id) }}\" class=\"btn btn-coral btn-lg rounded-pill flex-grow-1 fw-bold shadow-lg\">
                        <i class=\"fas fa-heart me-2\"></i> Apply to Adopt {{ pet.name }}
                    </a>
                    <a href=\"{{ url_for('pawbuddy_studio') }}\" class=\"btn btn-outline-custom btn-lg rounded-pill\" title=\"Check AI Compatibility\">
                        <i class=\"fas fa-magic\"></i>
                    </a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

with open('templates/pets/browse.html', 'w', encoding='utf-8') as f:
    f.write(browse_html)

with open('templates/pets/detail.html', 'w', encoding='utf-8') as f:
    f.write(detail_html)

print('Updated templates/pets/browse.html and detail.html successfully!')
