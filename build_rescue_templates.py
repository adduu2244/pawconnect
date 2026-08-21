import os

report_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <div class=\"row justify-content-center\">
        <div class=\"col-lg-9\">
            <div class=\"card card-custom p-4 p-md-5 border-top border-4 border-danger shadow-lg\">
                <div class=\"d-flex align-items-center justify-content-between mb-4\">
                    <div>
                        <span class=\"badge bg-rose-light text-rose-sos fw-bold px-3 py-1 rounded-pill\">
                            <i class=\"fas fa-ambulance me-1\"></i> Emergency Rescue SOS
                        </span>
                        <h2 class=\"fw-bold mt-2 mb-1 display-6\">Report an Animal in Distress</h2>
                        <p class=\"text-muted small mb-0\">Alert our rapid rescue network with photo, symptoms, and landmark address</p>
                    </div>
                    <div class=\"fs-1 text-danger\">
                        <i class=\"fas fa-hand-holding-medical\"></i>
                    </div>
                </div>

                <form method=\"POST\" action=\"{{ url_for('report_rescue') }}\" enctype=\"multipart/form-data\" class=\"adoption-confetti-form\">
                    <!-- Section 1: Incident details -->
                    <h6 class=\"fw-bold text-dark mb-3\"><i class=\"fas fa-exclamation-triangle text-danger me-2\"></i> 1. Animal Condition &amp; Urgency</h6>
                    <div class=\"row g-3 mb-4\">
                        <div class=\"col-md-4\">
                            <label class=\"form-label fw-bold small text-muted\">Report Type *</label>
                            <select name=\"report_type\" class=\"form-select rounded-3\" required>
                                <option value=\"Injured Animal\">Injured Animal (Wound / Fracture)</option>
                                <option value=\"Abandoned Animal\">Abandoned Animal / Puppies</option>
                                <option value=\"Stray in Danger\">Stray in Immediate Danger</option>
                                <option value=\"Cruelty / Abuse\">Cruelty / Abuse Case</option>
                            </select>
                        </div>
                        <div class=\"col-md-4\">
                            <label class=\"form-label fw-bold small text-muted\">Animal Species *</label>
                            <select name=\"animal_type\" class=\"form-select rounded-3\" required>
                                <option value=\"Dog\">🐶 Dog / Puppy</option>
                                <option value=\"Cat\">🐱 Cat / Kitten</option>
                                <option value=\"Bird\">🦜 Bird / Pigeon</option>
                                <option value=\"Cow / Cattle\">🐮 Cow / Cattle</option>
                                <option value=\"Other Animal\">🐾 Other Animal</option>
                            </select>
                        </div>
                        <div class=\"col-md-4\">
                            <label class=\"form-label fw-bold small text-muted\">Urgency Level *</label>
                            <select name=\"urgency\" class=\"form-select rounded-3\" required>
                                <option value=\"critical\">🔴 Critical (Life-threatening / Bleeding)</option>
                                <option value=\"high\" selected>🟠 High (Severe Pain / Immobility)</option>
                                <option value=\"medium\">🟡 Medium (Skin infection / Abandoned)</option>
                                <option value=\"low\">🔵 Low (General checkup)</option>
                            </select>
                        </div>
                        <div class=\"col-12\">
                            <label class=\"form-label fw-bold small text-muted\">Incident Description &amp; Visible Symptoms *</label>
                            <textarea name=\"description\" class=\"form-control rounded-4\" rows=\"3\" required placeholder=\"Describe injury condition, animal behavior (aggressive/frightened), and any safety precautions...\"></textarea>
                        </div>
                        <div class=\"col-12\">
                            <label class=\"form-label fw-bold small text-muted\">Upload Photo of Animal / Injury</label>
                            <input type=\"file\" name=\"rescue_image_file\" class=\"form-control rounded-3 mb-2\" id=\"rescue-file-input\">
                            <input type=\"url\" name=\"image_url\" class=\"form-control rounded-3\" placeholder=\"Or paste direct image URL (optional)\">
                            <div class=\"mt-3 text-center\" id=\"rescue-prev-container\" style=\"display: none;\">
                                <img id=\"rescue-img-prev\" src=\"\" alt=\"Preview\" class=\"img-fluid rounded-4 border shadow-sm\" style=\"max-height: 200px;\">
                            </div>
                        </div>
                    </div>

                    <!-- Section 2: Location (Clean textual fields, no map needed) -->
                    <h6 class=\"fw-bold text-dark mb-3\"><i class=\"fas fa-map-marker-alt text-danger me-2\"></i> 2. Incident Location &amp; Landmark</h6>
                    <div class=\"row g-3 mb-4\">
                        <div class=\"col-md-7\">
                            <label class=\"form-label fw-bold small text-muted\">Street Address / Area *</label>
                            <input type=\"text\" name=\"location_address\" id=\"location_address\" class=\"form-control rounded-3\" required placeholder=\"e.g. Near Link Road Signal, Opp D-Mart, Andheri West\">
                        </div>
                        <div class=\"col-md-5\">
                            <label class=\"form-label fw-bold small text-muted\">Prominent Landmark *</label>
                            <input type=\"text\" name=\"landmark\" class=\"form-control rounded-3\" required placeholder=\"e.g. Metro Pillar 142 / Bus Stop / Shop Name\">
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label fw-bold small text-muted\">City / Region *</label>
                            <input type=\"text\" name=\"city\" class=\"form-control rounded-3\" value=\"Mumbai\" required placeholder=\"e.g. Mumbai / Navi Mumbai / Thane\">
                        </div>
                        <div class=\"col-md-6\">
                            <label class=\"form-label fw-bold small text-muted\">Preferred Partner Shelter for Dispatch</label>
                            <select name=\"assigned_shelter_id\" class=\"form-select rounded-3\">
                                <option value=\"\">Auto-Assign Closest Available NGO Shelter</option>
                                <option value=\"1\">YODA - Youth Organization in Defence of Animals (Khar West)</option>
                                <option value=\"2\">BSPCA - Animal Hospital &amp; ICU (Parel)</option>
                                <option value=\"3\">AMTM - Animals Matter to Me (Malad West)</option>
                                <option value=\"4\">World For All Animal Care (Andheri East)</option>
                            </select>
                        </div>
                    </div>

                    <!-- Section 3: Contact details -->
                    <h6 class=\"fw-bold text-dark mb-3\"><i class=\"fas fa-phone text-danger me-2\"></i> 3. Reporter Contact Information</h6>
                    <div class=\"row g-3 mb-4\">
                        <div class=\"col-md-4\">
                            <label class=\"form-label fw-bold small text-muted\">Your Name *</label>
                            <input type=\"text\" name=\"reporter_name\" class=\"form-control rounded-3\" required value=\"{{ session.get('user_name', '') }}\" placeholder=\"Full Name\">
                        </div>
                        <div class=\"col-md-4\">
                            <label class=\"form-label fw-bold small text-muted\">Phone Number *</label>
                            <input type=\"tel\" name=\"reporter_phone\" class=\"form-control rounded-3\" required placeholder=\"+91 98765 43210\">
                        </div>
                        <div class=\"col-md-4\">
                            <label class=\"form-label fw-bold small text-muted\">Email (Optional)</label>
                            <input type=\"email\" name=\"reporter_email\" class=\"form-control rounded-3\" value=\"{{ session.get('user_email', '') }}\" placeholder=\"For rescue status alerts\">
                        </div>
                    </div>

                    <div class=\"d-flex justify-content-end gap-2\">
                        <a href=\"{{ url_for('index') }}\" class=\"btn btn-outline-custom rounded-pill px-4\">Cancel</a>
                        <button type=\"submit\" class=\"btn btn-danger btn-lg rounded-pill px-5 fw-bold shadow-lg\">
                            <i class=\"fas fa-bullhorn me-2\"></i> Dispatch Rescue Alert
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}

{% block extra_js %}
<script>
document.addEventListener('DOMContentLoaded', () => {
    const fileInput = document.getElementById('rescue-file-input');
    const prevContainer = document.getElementById('rescue-prev-container');
    const prevImg = document.getElementById('rescue-img-prev');

    if (fileInput && prevContainer && prevImg) {
        fileInput.addEventListener('change', (e) => {
            const file = e.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = (event) => {
                    prevImg.src = event.target.result;
                    prevContainer.style.display = 'block';
                };
                reader.readAsDataURL(file);
            } else {
                prevContainer.style.display = 'none';
            }
        });
    }
});
</script>
{% endblock %}
"""

track_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <div class=\"row justify-content-center\">
        <div class=\"col-lg-8\">
            <div class=\"card card-custom p-4 p-md-5 border-top border-4 border-danger shadow-lg\">
                <div class=\"d-flex justify-content-between align-items-start mb-4\">
                    <div>
                        <span class=\"badge bg-danger-subtle text-danger fw-bold px-3 py-1 rounded-pill\">Case Tracking</span>
                        <h2 class=\"fw-bold mt-2 mb-1 display-6\">Rescue Case #{{ report.id }}</h2>
                        <p class=\"text-muted small\">Reported on {{ report.created_at.strftime('%d %b %Y, %I:%M %p') }}</p>
                    </div>
                    <span class=\"badge bg-danger fs-6 px-3 py-2 rounded-pill text-uppercase\">{{ report.status }}</span>
                </div>

                <!-- 4-Stage Stepper -->
                <div class=\"timeline-stepper\">
                    <div class=\"step-node completed\">
                        <div class=\"step-circle\"><i class=\"fas fa-check\"></i></div>
                        <div class=\"step-label\">Reported</div>
                    </div>
                    <div class=\"step-node {% if report.status in ['assigned', 'in_progress', 'resolved'] %}completed{% elif report.status == 'reported' %}active{% endif %}\">
                        <div class=\"step-circle\"><i class=\"fas fa-ambulance\"></i></div>
                        <div class=\"step-label\">Assigned</div>
                    </div>
                    <div class=\"step-node {% if report.status in ['in_progress', 'resolved'] %}completed{% elif report.status == 'assigned' %}active{% endif %}\">
                        <div class=\"step-circle\"><i class=\"fas fa-notes-medical\"></i></div>
                        <div class=\"step-label\">Under Care</div>
                    </div>
                    <div class=\"step-node {% if report.status == 'resolved' %}completed active{% endif %}\">
                        <div class=\"step-circle\"><i class=\"fas fa-heart\"></i></div>
                        <div class=\"step-label\">Resolved</div>
                    </div>
                </div>

                <!-- Case Details Card -->
                <div class=\"p-4 bg-subtle rounded-4 border mb-4\">
                    <div class=\"row g-3 small\">
                        <div class=\"col-md-6\">
                            <strong>Animal:</strong> {{ report.animal_type }} ({{ report.report_type }})
                        </div>
                        <div class=\"col-md-6\">
                            <strong>Urgency:</strong> <span class=\"badge bg-danger\">{{ report.urgency|upper }}</span>
                        </div>
                        <div class=\"col-12\">
                            <strong>Location:</strong> {{ report.location_address }}, Landmark: {{ report.landmark }}, {{ report.city }}
                        </div>
                        <div class=\"col-12\">
                            <strong>Description:</strong> {{ report.description }}
                        </div>
                    </div>
                </div>

                <div class=\"d-flex justify-content-between\">
                    <a href=\"{{ url_for('index') }}\" class=\"btn btn-outline-custom rounded-pill px-4\">Back to Home</a>
                    <a href=\"{{ url_for('pawbuddy_studio') }}\" class=\"btn btn-hero-ai rounded-pill px-4\">Ask PawBuddy AI</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

with open('templates/rescue/report.html', 'w', encoding='utf-8') as f:
    f.write(report_html)

with open('templates/rescue/track.html', 'w', encoding='utf-8') as f:
    f.write(track_html)

print('Updated rescue templates successfully!')
