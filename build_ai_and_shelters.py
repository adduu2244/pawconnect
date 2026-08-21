import os

ai_studio_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <!-- Studio Header Banner -->
    <div class=\"hero-card-container p-4 p-md-5 mb-4\" style=\"background: var(--gradient-ai) !important;\">
        <div class=\"row align-items-center\">
            <div class=\"col-lg-8 z-2\">
                <span class=\"hero-badge-pill mb-3\">
                    <i class=\"fas fa-robot text-warning\"></i> PawBuddy AI Intelligence Suite
                </span>
                <h1 class=\"display-6 fw-bold text-white mb-2\">Intelligent Pet Adoption &amp; Rescue Advisor</h1>
                <p class=\"lead mb-0 text-white-90\" style=\"font-size: 1.05rem; line-height: 1.6; max-width: 620px;\">
                    AI-powered pet personality matchmaker, emergency stray first-aid triage, and personalized adoption care guidance.
                </p>
            </div>
            <div class=\"col-lg-4 text-center mt-4 mt-lg-0 z-2\">
                <div class=\"d-inline-flex align-items-center justify-content-center bg-white text-primary rounded-circle shadow-lg\" style=\"width: 100px; height: 100px; font-size: 2.8rem; border: 4px solid rgba(255,255,255,0.7);\">
                    <i class=\"fas fa-robot\"></i>
                </div>
            </div>
        </div>
    </div>

    <!-- Navigation Tabs for 4 AI Sub-modules -->
    <ul class=\"nav nav-pills nav-fill mb-4 p-2 bg-white rounded-pill shadow-sm border gap-2\" id=\"aiTabs\" role=\"tablist\">
        <li class=\"nav-item\" role=\"presentation\">
            <button class=\"nav-link active rounded-pill fw-bold py-2\" id=\"match-tab\" data-bs-toggle=\"tab\" data-bs-target=\"#match-pane\" type=\"button\" role=\"tab\">
                <i class=\"fas fa-magic text-warning me-1\"></i> AI Compatibility Quiz
            </button>
        </li>
        <li class=\"nav-item\" role=\"presentation\">
            <button class=\"nav-link rounded-pill fw-bold py-2\" id=\"triage-tab\" data-bs-toggle=\"tab\" data-bs-target=\"#triage-pane\" type=\"button\" role=\"tab\">
                <i class=\"fas fa-kit-medical text-danger me-1\"></i> Emergency First-Aid Triage
            </button>
        </li>
        <li class=\"nav-item\" role=\"presentation\">
            <button class=\"nav-link rounded-pill fw-bold py-2\" id=\"guide-tab\" data-bs-toggle=\"tab\" data-bs-target=\"#guide-pane\" type=\"button\" role=\"tab\">
                <i class=\"fas fa-clipboard-check text-success me-1\"></i> Adoption &amp; Care Guide
            </button>
        </li>
        <li class=\"nav-item\" role=\"presentation\">
            <button class=\"nav-link rounded-pill fw-bold py-2\" id=\"chat-tab\" data-bs-toggle=\"tab\" data-bs-target=\"#chat-pane\" type=\"button\" role=\"tab\">
                <i class=\"fas fa-comments text-info me-1\"></i> 24/7 AI Chatbot
            </button>
        </li>
    </ul>

    <!-- Tab Panes Content -->
    <div class=\"tab-content\" id=\"aiTabContent\">
        <!-- 1. AI Compatibility Quiz -->
        <div class=\"tab-pane fade show active\" id=\"match-pane\" role=\"tabpanel\">
            <div class=\"row g-4\">
                <div class=\"col-lg-5\">
                    <div class=\"card card-custom p-4\">
                        <h5 class=\"fw-bold mb-3\"><i class=\"fas fa-sliders-h text-primary me-2\"></i> Your Lifestyle &amp; Home</h5>
                        <form id=\"ai-match-form\">
                            <div class=\"mb-3\">
                                <label class=\"form-label small fw-bold text-muted\">Preferred Companion</label>
                                <select class=\"form-select rounded-3\" id=\"pref-species\">
                                    <option value=\"Any\">Any Companion (Dog, Cat, Rabbit, Bird)</option>
                                    <option value=\"Dog\">🐶 Dog</option>
                                    <option value=\"Cat\">🐱 Cat</option>
                                    <option value=\"Rabbit\">🐰 Rabbit</option>
                                    <option value=\"Bird\">🦜 Bird</option>
                                </select>
                            </div>
                            <div class=\"mb-3\">
                                <label class=\"form-label small fw-bold text-muted\">Living Space</label>
                                <select class=\"form-select rounded-3\" id=\"pref-home\">
                                    <option value=\"apartment\">Apartment / Flat</option>
                                    <option value=\"house\">Independent House with Yard</option>
                                    <option value=\"villa\">Spacious Villa / Farmhouse</option>
                                </select>
                            </div>
                            <div class=\"mb-3\">
                                <label class=\"form-label small fw-bold text-muted\">Daily Activity Routine</label>
                                <select class=\"form-select rounded-3\" id=\"pref-activity\">
                                    <option value=\"moderate\">Moderate (Daily walks &amp; gentle play)</option>
                                    <option value=\"high\">High (Running, outdoor hiking)</option>
                                    <option value=\"low\">Low (Cozy indoor cuddle buddy)</option>
                                </select>
                            </div>
                            <div class=\"mb-3\">
                                <label class=\"form-label small fw-bold text-muted\">Hours Pet will be Alone Daily</label>
                                <input type=\"range\" class=\"form-range\" id=\"pref-alone\" min=\"1\" max=\"10\" value=\"4\" oninput=\"document.getElementById('alone-val').innerText = this.value\">
                                <div class=\"d-flex justify-content-between small text-muted\">
                                    <span>1 hour</span>
                                    <strong id=\"alone-val\" class=\"text-primary\">4</strong> hrs/day
                                    <span>10 hours</span>
                                </div>
                            </div>
                            <div class=\"mb-4\">
                                <div class=\"form-check form-switch mb-2\">
                                    <input class=\"form-check-input\" type=\"checkbox\" id=\"pref-kids\" checked>
                                    <label class=\"form-check-label small fw-semibold\" for=\"pref-kids\">Children in household</label>
                                </div>
                                <div class=\"form-check form-switch\">
                                    <input class=\"form-check-input\" type=\"checkbox\" id=\"pref-other-pets\">
                                    <label class=\"form-check-label small fw-semibold\" for=\"pref-other-pets\">Other pets in household</label>
                                </div>
                            </div>
                            <button type=\"button\" class=\"btn btn-coral w-100 rounded-pill fw-bold py-2 shadow-sm\" id=\"btn-run-match\">
                                <i class=\"fas fa-magic me-1\"></i> Calculate AI Match
                            </button>
                        </form>
                    </div>
                </div>

                <div class=\"col-lg-7\">
                    <div class=\"card card-custom p-4 h-100\">
                        <div class=\"d-flex justify-content-between align-items-center mb-3\">
                            <h5 class=\"fw-bold mb-0\"><i class=\"fas fa-award text-warning me-2\"></i> Matched Recommendations</h5>
                            <span class=\"badge bg-success px-3 py-1 rounded-pill\" id=\"match-status-badge\">Ready</span>
                        </div>
                        <div id=\"ai-results-container\" class=\"row g-3\">
                            <div class=\"col-12 text-center py-5 text-muted\">
                                <i class=\"fas fa-paw fs-1 mb-3 text-primary opacity-50\"></i>
                                <h6 class=\"fw-bold\">Ready to find your match!</h6>
                                <p class=\"small\">Adjust your lifestyle criteria on the left and click <strong>Calculate AI Match</strong>.</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- 2. Emergency First-Aid Triage -->
        <div class="tab-pane fade" id="triage-pane" role="tabpanel">
            <div class="row g-4">
                <div class="col-lg-6">
                    <div class="card card-custom p-4">
                        <h5 class="fw-bold text-danger mb-3"><i class="fas fa-kit-medical me-2"></i> Immediate Emergency First-Aid Procedures</h5>
                        <p class="small text-muted">Step-by-step guidance while rescue ambulances or veterinary teams are en route:</p>

                        <div class="accordion accordion-flush" id="firstAidAccordion">
                            <div class="accordion-item border rounded-3 mb-2 overflow-hidden">
                                <h2 class="accordion-header">
                                    <button class="accordion-button collapsed fw-bold text-danger bg-light" type="button" data-bs-toggle="collapse" data-bs-target="#fa1">
                                        🩸 Bleeding Wounds &amp; Lacerations
                                    </button>
                                </h2>
                                <div id="fa1" class="accordion-collapse collapse" data-bs-parent="#firstAidAccordion">
                                    <div class="accordion-body small">
                                        • Apply direct, firm pressure with a clean cloth or sterile gauze.<br>
                                        • Do NOT remove embedded glass or foreign objects yourself.<br>
                                        • Keep the animal warm and minimize movement to prevent shock.<br>
                                        • <strong>Never</strong> administer human painkillers (Ibuprofen / Paracetamol are toxic to pets).
                                    </div>
                                </div>
                            </div>

                            <div class="accordion-item border rounded-3 mb-2 overflow-hidden">
                                <h2 class="accordion-header">
                                    <button class="accordion-button collapsed fw-bold text-warning bg-light" type="button" data-bs-toggle="collapse" data-bs-target="#fa2">
                                        ☀️ Heatstroke &amp; Dehydration
                                    </button>
                                </h2>
                                <div id="fa2" class="accordion-collapse collapse" data-bs-parent="#firstAidAccordion">
                                    <div class="accordion-body small">
                                        • Move animal into cool shade immediately.<br>
                                        • Wet paws, neck, and abdomen with room temperature water (NOT ice water).<br>
                                        • Provide small sips of clean fresh water with a pinch of electrolytes if conscious.
                                    </div>
                                </div>
                            </div>

                            <div class="accordion-item border rounded-3 mb-2 overflow-hidden">
                                <h2 class="accordion-header">
                                    <button class="accordion-button collapsed fw-bold text-primary bg-light" type="button" data-bs-toggle="collapse" data-bs-target="#fa3">
                                        🦴 Suspected Bone Fracture
                                    </button>
                                </h2>
                                <div id="fa3" class="accordion-collapse collapse" data-bs-parent="#firstAidAccordion">
                                    <div class="accordion-body small">
                                        • Do NOT attempt to straighten or set broken limbs.<br>
                                        • Gently transport the animal using a flat wooden board, blanket, or cardboard stretcher.<br>
                                        • Muzzle gently with a soft cloth if the animal snaps out of severe pain.
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="col-lg-6">
                    <div class="card card-custom p-4 text-center">
                        <div class="fs-1 text-danger mb-2"><i class="fas fa-phone-volume"></i></div>
                        <h5 class="fw-bold mb-2">Need Immediate On-Ground Shelter Rescue?</h5>
                        <p class="text-muted small mb-4">Submit an instant emergency SOS report to dispatch local ambulance and rescue volunteers.</p>
                        <div>
                            <a href="{{ url_for('report_rescue') }}" class="btn btn-danger btn-lg rounded-pill px-5 fw-bold shadow">
                                <i class="fas fa-ambulance me-2"></i> Report SOS Rescue Incident
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- 3. Adoption Guide -->
        <div class="tab-pane fade" id="guide-pane" role="tabpanel">
            <div class="card card-custom p-4 p-md-5">
                <h4 class="fw-bold mb-4"><i class="fas fa-clipboard-list text-success me-2"></i> First-Time Adopter Complete Checklist</h4>
                <div class="row g-4">
                    <div class="col-md-4">
                        <div class="p-3 bg-subtle rounded-4 h-100">
                            <h6 class="fw-bold text-primary mb-2">1. Home Preparation</h6>
                            <ul class="small text-muted list-unstyled d-flex flex-column gap-2 mb-0">
                                <li>• Pet-proof balcony &amp; windows</li>
                                <li>• Food &amp; water bowls ready</li>
                                <li>• Cozy bed or crate area</li>
                            </ul>
                        </div>
                    </div>
                    <div class="col-md-4">
                        <div class="p-3 bg-subtle rounded-4 h-100">
                            <h6 class="fw-bold text-success mb-2">2. Veterinary Health</h6>
                            <ul class="small text-muted list-unstyled d-flex flex-column gap-2 mb-0">
                                <li>• Locate nearest 24/7 vet clinic</li>
                                <li>• Annual vaccination schedule</li>
                                <li>• Monthly anti-tick &amp; deworming</li>
                            </ul>
                        </div>
                    </div>
                    <div class="col-md-4">
                        <div class="p-3 bg-subtle rounded-4 h-100">
                            <h6 class="fw-bold text-coral-primary mb-2">3. Adjustment Period (3-3-3 Rule)</h6>
                            <ul class="small text-muted list-unstyled d-flex flex-column gap-2 mb-0">
                                <li>• 3 days to decompress</li>
                                <li>• 3 weeks to learn routine</li>
                                <li>• 3 months to feel fully at home</li>
                            </ul>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- 4. 24/7 AI Chatbot -->
        <div class="tab-pane fade" id="chat-pane" role="tabpanel">
            <div class="card card-custom p-4">
                <h5 class="fw-bold mb-3"><i class="fas fa-robot text-primary me-2"></i> PawBuddy AI Interactive Assistant</h5>
                <p class="small text-muted mb-4">Ask any pet welfare, nutritional, behavioral, or shelter procedure question:</p>
                <div class="p-3 bg-subtle rounded-4 mb-3" style="min-height: 220px;" id="studio-chat-display">
                    <div class="d-flex gap-2 align-items-start mb-3">
                        <div class="bg-primary text-white rounded-circle p-2 d-flex align-items-center justify-content-center" style="width: 36px; height: 36px;">
                            <i class="fas fa-robot"></i>
                        </div>
                        <div class="bg-white p-3 rounded-4 shadow-sm small text-dark">
                            Hello! I am ready to answer your animal welfare queries. Try typing below or click the floating widget button on the bottom right!
                        </div>
                    </div>
                </div>
                <div class="d-flex gap-2">
                    <input type="text" class="form-control rounded-pill px-4" id="studio-chat-input" placeholder="Ask PawBuddy (e.g. Best diet for an adopted indie puppy?)...">
                    <button class="btn btn-coral rounded-pill px-4 fw-bold" id="studio-chat-btn">Ask AI</button>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}

{% block extra_js %}
<script>
document.addEventListener('DOMContentLoaded', () => {
    const studioInput = document.getElementById('studio-chat-input');
    const studioBtn = document.getElementById('studio-chat-btn');
    const studioDisplay = document.getElementById('studio-chat-display');

    if (studioBtn && studioInput && studioDisplay) {
        studioBtn.addEventListener('click', async () => {
            const val = studioInput.value.trim();
            if (!val) return;

            studioDisplay.innerHTML += 
                <div class="d-flex justify-content-end mb-3">
                    <div class="bg-primary text-white p-3 rounded-4 shadow-sm small"></div>
                </div>
            ;
            studioInput.value = '';

            try {
                const res = await fetch('/api/pawbuddy/chat', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({ message: val })
                });
                const data = await res.json();
                studioDisplay.innerHTML += 
                    <div class="d-flex gap-2 align-items-start mb-3">
                        <div class="bg-primary text-white rounded-circle p-2 d-flex align-items-center justify-content-center" style="width: 36px; height: 36px;"><i class="fas fa-robot"></i></div>
                        <div class="bg-white p-3 rounded-4 shadow-sm small text-dark"></div>
                    </div>
                ;
            } catch (e) {
                studioDisplay.innerHTML += <div class="text-danger small">Network error. Please try again.</div>;
            }
        });
    }
});
</script>
{% endblock %}
"""

shelters_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"container py-4\">
    <!-- Header Banner -->
    <div class=\"d-flex flex-column flex-md-row justify-content-between align-items-md-center gap-3 mb-4\">
        <div>
            <span class=\"badge bg-emerald-light text-emerald-primary fw-bold px-3 py-1 rounded-pill\">Verified Rescue Network</span>
            <h2 class=\"fw-bold mt-1 mb-0 display-6\">Partner Animal Shelters &amp; Veterinary NGOs</h2>
            <p class=\"text-muted small\">Certified rescue shelters equipped for emergency admissions, inpatient medical care, and adoptions</p>
        </div>
        <a href=\"{{ url_for('report_rescue') }}\" class=\"btn btn-danger rounded-pill fw-bold shadow-sm\">
            <i class=\"fas fa-ambulance me-1\"></i> Report Emergency Rescue
        </a>
    </div>

    <!-- Shelters Directory Cards Grid (No map widgets, clean textual cards) -->
    <div class=\"row g-4\">
        {% for s in shelters %}
            <div class=\"col-md-6 col-lg-6\">
                <div class=\"card card-custom h-100 p-4 border-top border-4 border-primary shadow-sm\">
                    <div class=\"d-flex justify-content-between align-items-start mb-3\">
                        <div>
                            <div class=\"d-flex align-items-center gap-2 mb-1\">
                                <h5 class=\"fw-bold text-dark mb-0\">{{ s.name }}</h5>
                                <span class=\"badge bg-success-subtle text-success rounded-pill small\"><i class=\"fas fa-check-circle me-1\"></i>Verified</span>
                            </div>
                            <span class=\"small text-muted\"><i class=\"fas fa-user-tie me-1\"></i> Contact: {{ s.contact_person }}</span>
                        </div>
                        <span class=\"badge bg-primary px-3 py-2 rounded-pill small\">
                            Occupancy: {{ s.current_occupancy }}/{{ s.capacity }}
                        </span>
                    </div>

                    <p class=\"text-secondary small mb-3\">{{ s.description }}</p>

                    <div class=\"p-3 bg-subtle rounded-4 border mb-3\">
                        <div class=\"row g-2 small\">
                            <div class=\"col-12\">
                                <i class=\"fas fa-map-marker-alt text-danger me-2\"></i>
                                <strong>Address:</strong> {{ s.address }}, {{ s.city }}, {{ s.state }}
                            </div>
                            <div class=\"col-sm-6\">
                                <i class=\"fas fa-phone text-success me-2\"></i>
                                <strong>Helpline:</strong> {{ s.phone }}
                            </div>
                            <div class=\"col-sm-6\">
                                <i class=\"fas fa-envelope text-primary me-2\"></i>
                                <strong>Email:</strong> {{ s.email }}
                            </div>
                        </div>
                    </div>

                    <div class=\"mt-auto d-flex gap-2\">
                        <a href=\"tel:{{ s.phone }}\" class=\"btn btn-success btn-sm rounded-pill flex-grow-1 fw-bold\">
                            <i class=\"fas fa-phone-alt me-1\"></i> Call Emergency Helpline
                        </a>
                        <a href=\"mailto:{{ s.email }}\" class=\"btn btn-outline-primary btn-sm rounded-pill px-3\">
                            <i class=\"fas fa-envelope me-1\"></i> Email
                        </a>
                    </div>
                </div>
            </div>
        {% else %}
            <div class=\"col-12 text-center py-5 text-muted\">
                <p>No registered partner shelters found.</p>
            </div>
        {% endfor %}
    </div>
</div>
{% endblock %}
"""

with open('templates/pawbuddy/ai_studio.html', 'w', encoding='utf-8') as f:
    f.write(ai_studio_html)

with open('templates/future_scope/shelters_map.html', 'w', encoding='utf-8') as f:
    f.write(shelters_html)

print('Updated ai_studio.html and shelters_map.html successfully!')
