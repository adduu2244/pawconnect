import os

lost_found_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <div class=\"d-flex flex-column flex-md-row justify-content-between align-items-md-center gap-3 mb-4\">
        <div>
            <span class=\"badge bg-amber-light text-amber-dark fw-bold px-3 py-1 rounded-pill\">Community Alerts</span>
            <h2 class=\"fw-bold mt-1 mb-0 display-6\">Lost &amp; Found Pets Bulletin</h2>
            <p class=\"text-muted small\">Reuniting lost pets with their worried families across Mumbai</p>
        </div>
        <a href=\"{{ url_for('report_rescue') }}\" class=\"btn btn-coral rounded-pill fw-bold shadow-sm\">
            <i class=\"fas fa-plus me-1\"></i> Post Lost/Found Report
        </a>
    </div>

    <div class=\"row g-4\">
        {% for pet in pets %}
            <div class=\"col-md-6 col-lg-4\">
                <div class=\"pet-card-modern\">
                    <div class=\"pet-img-wrap\">
                        <img src=\"{{ pet.image_url }}\" alt=\"{{ pet.pet_name or 'Lost Pet' }}\">
                        <span class=\"pet-tag-species\">{{ pet.species }}</span>
                        <span class=\"pet-tag-status {% if pet.report_type == 'lost' %}status-urgent{% else %}status-available{% endif %}\">
                            {{ pet.report_type|upper }}
                        </span>
                    </div>
                    <div class=\"pet-card-body\">
                        <h5 class=\"pet-name-title\">{{ pet.pet_name or 'Unnamed Stray / Pet' }}</h5>
                        <div class=\"pet-meta-row\">
                            <span><i class=\"fas fa-tag text-primary me-1\"></i> {{ pet.breed or 'Unknown' }}</span>
                            <span>•</span>
                            <span>{{ pet.gender }}</span>
                        </div>
                        <p class=\"small text-muted mb-2\"><i class=\"fas fa-map-marker-alt text-danger me-1\"></i> {{ pet.last_seen_location }}, {{ pet.landmark }}</p>
                        <p class=\"small text-secondary mb-3\">{{ pet.description }}</p>
                        <div class=\"mt-auto d-flex justify-content-between align-items-center\">
                            <span class=\"small text-muted\"><i class=\"fas fa-phone text-success me-1\"></i> {{ pet.contact_phone }}</span>
                            <a href=\"tel:{{ pet.contact_phone }}\" class=\"btn btn-sm btn-outline-success rounded-pill px-3\">Call Finder</a>
                        </div>
                    </div>
                </div>
            </div>
        {% else %}
            <div class=\"col-12 text-center py-5 text-muted\">
                <p>No lost or found pet reports currently logged.</p>
            </div>
        {% endfor %}
    </div>
</div>
{% endblock %}
"""

rescue_detail_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <div class=\"row justify-content-center\">
        <div class=\"col-lg-8\">
            <div class=\"card card-custom p-4 p-md-5 border-top border-4 border-danger shadow-lg\">
                <div class=\"d-flex justify-content-between align-items-start mb-4\">
                    <div>
                        <span class=\"badge bg-danger-subtle text-danger fw-bold px-3 py-1 rounded-pill\">Shelter Incident Dispatch</span>
                        <h2 class=\"fw-bold mt-2 mb-1 display-6\">Case #{{ report.id }} - {{ report.animal_type }}</h2>
                        <small class=\"text-muted\">Reported: {{ report.created_at.strftime('%d %b %Y, %I:%M %p') }}</small>
                    </div>
                    <span class=\"badge bg-danger fs-6 px-3 py-2 rounded-pill text-uppercase\">{{ report.status }}</span>
                </div>

                <div class=\"p-4 bg-subtle rounded-4 border mb-4\">
                    <div class=\"row g-3 small\">
                        <div class=\"col-md-6\"><strong>Incident Type:</strong> {{ report.report_type }}</div>
                        <div class=\"col-md-6\"><strong>Urgency:</strong> <span class=\"badge bg-danger\">{{ report.urgency|upper }}</span></div>
                        <div class=\"col-12\"><strong>Location:</strong> {{ report.location_address }}, Landmark: {{ report.landmark }}, {{ report.city }}</div>
                        <div class=\"col-12\"><strong>Description:</strong> {{ report.description }}</div>
                        <div class=\"col-md-6\"><strong>Reporter:</strong> {{ report.reporter_name }}</div>
                        <div class=\"col-md-6\"><strong>Contact:</strong> <a href=\"tel:{{ report.reporter_phone }}\">{{ report.reporter_phone }}</a></div>
                    </div>
                </div>

                <form method=\"POST\" action=\"{{ url_for('shelter_rescue_detail', report_id=report.id) }}\">
                    <h6 class=\"fw-bold text-dark mb-3\">Update Dispatch Status &amp; Medical Log</h6>
                    <div class=\"row g-3 mb-4\">
                        <div class=\"col-md-6\">
                            <label class=\"form-label small fw-bold text-muted\">Case Status</label>
                            <select name=\"status\" class=\"form-select rounded-3\">
                                <option value=\"reported\" {% if report.status == 'reported' %}selected{% endif %}>Reported</option>
                                <option value=\"assigned\" {% if report.status == 'assigned' %}selected{% endif %}>Assigned to Shelter Rescuer</option>
                                <option value=\"in_progress\" {% if report.status == 'in_progress' %}selected{% endif %}>In Progress / Under Medical Care</option>
                                <option value=\"resolved\" {% if report.status == 'resolved' %}selected{% endif %}>Resolved / Safe</option>
                            </select>
                        </div>
                        <div class=\"col-12\">
                            <label class=\"form-label small fw-bold text-muted\">Medical Treatment / Action Notes</label>
                            <textarea name=\"notes\" class=\"form-control rounded-4\" rows=\"3\" placeholder=\"e.g. Wound cleaned, administered antibiotics, kept in ICU ward 2...\"></textarea>
                        </div>
                    </div>

                    <div class=\"d-flex justify-content-end gap-2\">
                        <a href=\"{{ url_for('shelter_dashboard') }}\" class=\"btn btn-outline-custom rounded-pill px-4\">Back to Dashboard</a>
                        <button type=\"submit\" class=\"btn btn-coral btn-lg rounded-pill px-5 fw-bold shadow-lg\">
                            Save Update
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

with open('templates/future_scope/lost_found.html', 'w', encoding='utf-8') as f:
    f.write(lost_found_html)

with open('templates/shelter/rescue_detail.html', 'w', encoding='utf-8') as f:
    f.write(rescue_detail_html)

print('Updated lost_found and rescue_detail templates successfully!')
