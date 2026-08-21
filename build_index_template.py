import os

index_html = """{% extends \"base.html\" %}

{% block content %}
<div class=\"hero-wrapper px-2 px-md-3 pt-2\">
    <!-- Curved Gradient Hero Container -->
    <section class=\"hero-card-container\">
        <div class=\"container-fluid py-2 py-lg-4\">
            <div class=\"row align-items-center g-4 g-lg-5\">
                <!-- Left Hero Content -->
                <div class=\"col-lg-6 z-2\">
                    <div class=\"hero-badge-pill mb-3\">
                        <i class=\"fas fa-heart text-danger\"></i>
                        <span>Smart Animal Welfare &amp; Rescue Portal</span>
                    </div>

                    <h1 class=\"hero-main-title mb-3\">
                        Connecting Animals in Need with <span class=\"gradient-text-hero\">People Who Care.</span>
                    </h1>

                    <p class=\"hero-subtitle mb-4\">
                        A centralized platform integrating intelligent pet matching, rapid emergency rescue reporting, verified shelter networks, and our 24/7 AI Assistant PawBuddy.
                    </p>

                    <!-- Quick Search Bar inside Hero -->
                    <div class=\"p-2 bg-white rounded-pill shadow-lg mb-4 d-flex align-items-center max-w-500\" style=\"max-width: 520px;\">
                        <i class=\"fas fa-search text-muted ms-3 me-2\"></i>
                        <form action=\"{{ url_for('browse_pets') }}\" method=\"GET\" class=\"d-flex flex-grow-1 align-items-center\">
                            <input type=\"text\" name=\"q\" class=\"form-control border-0 shadow-none bg-transparent py-2\" placeholder=\"Search dogs, cats, breed, or age...\">
                            <button type=\"submit\" class=\"btn btn-coral rounded-pill px-4 py-2 fw-bold text-nowrap\">Find Pet</button>
                        </form>
                    </div>

                    <!-- Action Buttons -->
                    <div class=\"d-flex flex-wrap gap-3 align-items-center\">
                        <a href=\"{{ url_for('browse_pets') }}\" class=\"btn-hero-primary\">
                            <i class=\"fas fa-paw\"></i> Adopt a Pet
                        </a>
                        <a href=\"{{ url_for('report_rescue') }}\" class=\"btn-hero-secondary\">
                            <i class=\"fas fa-ambulance\"></i> Report Injured Animal
                        </a>
                        <a href=\"{{ url_for('pawbuddy_studio') }}\" class=\"btn-hero-ai\">
                            <i class=\"fas fa-magic\"></i> AI Match Quiz
                        </a>
                    </div>
                </div>

                <!-- Right Hero Image with 3D Floating Badges -->
                <div class=\"col-lg-6 text-center z-2\">
                    <div class=\"hero-visual-box\">
                        <img src=\"{{ url_for('static', filename='img/hero-pets.jpg') }}\" 
                             alt=\"Adoptable Pets - PawConnect\" 
                             class=\"hero-main-img img-fluid\">

                        <!-- 3D Floating Badge 1: AI Match -->
                        <div class=\"floating-badge floating-badge-1\">
                            <div class=\"badge-icon-square\" style=\"background: var(--gradient-ai);\">
                                <i class=\"fas fa-sparkles\"></i>
                            </div>
                            <div class=\"text-start\">
                                <div class=\"fw-bold text-dark small\">PawBuddy Match</div>
                                <small class=\"text-success fw-bold\">98% Compatibility</small>
                            </div>
                        </div>

                        <!-- 3D Floating Badge 2: Emergency Rescue Resolved -->
                        <div class=\"floating-badge floating-badge-2\">
                            <div class=\"badge-icon-square\" style=\"background: var(--gradient-emerald);\">
                                <i class=\"fas fa-shield-heart\"></i>
                            </div>
                            <div class=\"text-start\">
                                <div class=\"fw-bold text-dark small\">Rapid Rescue Team</div>
                                <small class=\"text-muted\">Shelters On Call 24/7</small>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- Decorative Paw Background Motif -->
        <div class=\"hero-deco-paw d-none d-lg-block\">
            <i class=\"fas fa-paw\"></i>
        </div>
    </section>

    <!-- Floating Statistics Impact Bar -->
    <div class=\"container impact-stats-wrapper\">
        <div class=\"stats-card-glass\">
            <div class=\"row g-3 text-center align-items-center\">
                <!-- 1. Available Pets -->
                <div class=\"col-6 col-lg-3 border-end-lg\">
                    <div class=\"stats-item justify-content-center\">
                        <div class=\"stats-icon-circle icon-circle-coral\">
                            <i class=\"fas fa-paw\"></i>
                        </div>
                        <div class=\"text-start\">
                            <div class=\"stats-number gradient-text-coral\">{{ stats.pets_available }}</div>
                            <div class=\"stats-title\">Pets Waiting for Home</div>
                        </div>
                    </div>
                </div>

                <!-- 2. Adoptions Completed -->
                <div class=\"col-6 col-lg-3 border-end-lg\">
                    <div class=\"stats-item justify-content-center\">
                        <div class=\"stats-icon-circle icon-circle-emerald\">
                            <i class=\"fas fa-heart\"></i>
                        </div>
                        <div class=\"text-start\">
                            <div class=\"stats-number text-success\">{{ stats.adoptions_count }}</div>
                            <div class=\"stats-title\">Successful Adoptions</div>
                        </div>
                    </div>
                </div>

                <!-- 3. Rescue Missions Handled -->
                <div class=\"col-6 col-lg-3 border-end-lg\">
                    <div class=\"stats-item justify-content-center\">
                        <div class=\"stats-icon-circle icon-circle-sos\">
                            <i class=\"fas fa-ambulance\"></i>
                        </div>
                        <div class=\"text-start\">
                            <div class=\"stats-number text-danger\">{{ stats.rescues_handled }}</div>
                            <div class=\"stats-title\">Rescues Coordinated</div>
                        </div>
                    </div>
                </div>

                <!-- 4. Verified Shelters -->
                <div class=\"col-6 col-lg-3\">
                    <div class=\"stats-item justify-content-center\">
                        <div class=\"stats-icon-circle icon-circle-amber\">
                            <i class=\"fas fa-hospital\"></i>
                        </div>
                        <div class=\"text-start\">
                            <div class=\"stats-number text-warning\">{{ stats.shelters_count }}</div>
                            <div class=\"stats-title\">Verified Shelters &amp; NGOs</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>

<!-- Interactive Transformation Story (Before & After Slider) -->
<section class=\"py-5 mt-4\">
    <div class=\"container\">
        <div class=\"text-center mb-5\">
            <span class=\"badge bg-success-subtle text-success fw-bold px-3 py-2 rounded-pill text-uppercase\">Real Impact Stories</span>
            <h2 class=\"fw-bold mt-2 display-6\">From Street Distress to Loving Homes</h2>
            <p class=\"text-muted\">Slide across to see the remarkable recovery of Rocky, rescued in Mumbai and now adopted!</p>
        </div>

        <div class=\"row justify-content-center\">
            <div class=\"col-lg-8\">
                <div class=\"transformation-slider-wrap\">
                    <!-- After Image -->
                    <img src=\"https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=1200&q=80\" 
                         alt=\"Adopted Dog Rocky - Happy and Healthy\" 
                         class=\"slider-img slider-img-after\">

                    <!-- Before Image Container -->
                    <div class=\"slider-img-before-wrap\">
                        <img src=\"https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=1200&q=80\" 
                             alt=\"Rescued Stray Puppy\" 
                             class=\"slider-img slider-img-before\">
                    </div>

                    <!-- Drag Handle -->
                    <div class=\"slider-handle\">
                        <div class=\"slider-handle-button\">
                            <i class=\"fas fa-arrows-alt-h\"></i>
                        </div>
                    </div>

                    <!-- Labels -->
                    <div class=\"slider-badge-label badge-before\"><i class=\"fas fa-ambulance me-1\"></i> Injured / Rescued</div>
                    <div class=\"slider-badge-label badge-after\"><i class=\"fas fa-heart me-1\"></i> Adopted &amp; Thriving</div>
                </div>
                <div class=\"text-center mt-3 text-muted small\">
                    <i class=\"fas fa-info-circle me-1\"></i> <em>Drag the slider left or right to reveal the transformation</em>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- Core Modules Section (Matching Poster System Architecture) -->
<section class=\"py-5 bg-subtle\">
    <div class=\"container\">
        <div class=\"text-center mb-5\">
            <span class=\"badge bg-primary-subtle text-primary fw-bold px-3 py-2 rounded-pill text-uppercase\">System Architecture</span>
            <h2 class=\"fw-bold mt-2 display-6\">Core Modules &amp; Integrated Features</h2>
            <p class=\"text-muted\">Building a complete digital ecosystem for ethical animal welfare</p>
        </div>

        <div class=\"row g-4\">
            <!-- 1. User Module -->
            <div class=\"col-md-6 col-lg-3\">
                <div class=\"feature-card-glow card-theme-user\">
                    <div class=\"module-icon-wrap module-icon-user\">
                        <i class=\"fas fa-user-circle\"></i>
                    </div>
                    <h5 class=\"fw-bold mb-3\">User Module</h5>
                    <ul class=\"feature-list\">
                        <li><i class=\"fas fa-check-circle text-primary\"></i> User Registration &amp; Auth</li>
                        <li><i class=\"fas fa-check-circle text-primary\"></i> Adopter Profile Management</li>
                        <li><i class=\"fas fa-check-circle text-primary\"></i> Multi-Filter Pet Search</li>
                        <li><i class=\"fas fa-check-circle text-primary\"></i> Real-time Application Status</li>
                    </ul>
                    <a href=\"{{ url_for('browse_pets') }}\" class=\"btn btn-indigo btn-sm rounded-pill mt-auto fw-bold\">Explore Pets</a>
                </div>
            </div>

            <!-- 2. Adoption Module -->
            <div class=\"col-md-6 col-lg-3\">
                <div class=\"feature-card-glow card-theme-adopt\">
                    <div class=\"module-icon-wrap module-icon-adopt\">
                        <i class=\"fas fa-home-heart\"></i>
                    </div>
                    <h5 class=\"fw-bold mb-3\">Adoption Module</h5>
                    <ul class=\"feature-list\">
                        <li><i class=\"fas fa-check-circle text-coral-primary\"></i> Detailed Pet Profiles</li>
                        <li><i class=\"fas fa-check-circle text-coral-primary\"></i> Age, Breed &amp; Size Traits</li>
                        <li><i class=\"fas fa-check-circle text-coral-primary\"></i> Verified Vaccination Cards</li>
                        <li><i class=\"fas fa-check-circle text-coral-primary\"></i> Easy Digital Request Flow</li>
                    </ul>
                    <a href=\"{{ url_for('browse_pets') }}\" class=\"btn btn-coral btn-sm rounded-pill mt-auto fw-bold\">Start Adoption</a>
                </div>
            </div>

            <!-- 3. Rescue Module (SOS) -->
            <div class=\"col-md-6 col-lg-3\">
                <div class=\"feature-card-glow card-theme-rescue\">
                    <div class=\"module-icon-wrap module-icon-rescue\">
                        <i class=\"fas fa-ambulance\"></i>
                    </div>
                    <h5 class=\"fw-bold mb-3\">Rescue Module (SOS)</h5>
                    <ul class=\"feature-list\">
                        <li><i class=\"fas fa-check-circle text-danger\"></i> Report Injured Strays</li>
                        <li><i class=\"fas fa-check-circle text-danger\"></i> Photo &amp; Symptom Upload</li>
                        <li><i class=\"fas fa-check-circle text-danger\"></i> Textual Landmark Dispatch</li>
                        <li><i class=\"fas fa-check-circle text-danger\"></i> 4-Stage Status Tracking</li>
                    </ul>
                    <a href=\"{{ url_for('report_rescue') }}\" class=\"btn btn-danger btn-sm rounded-pill mt-auto fw-bold\">Report SOS</a>
                </div>
            </div>

            <!-- 4. AI Module (PawBuddy) -->
            <div class=\"col-md-6 col-lg-3\">
                <div class=\"feature-card-glow card-theme-ai\">
                    <div class=\"module-icon-wrap module-icon-ai\">
                        <i class=\"fas fa-robot\"></i>
                    </div>
                    <h5 class=\"fw-bold mb-3\">AI Module (PawBuddy)</h5>
                    <ul class=\"feature-list\">
                        <li><i class=\"fas fa-check-circle text-warning\"></i> Pet Compatibility Algorithm</li>
                        <li><i class=\"fas fa-check-circle text-warning\"></i> Emergency Triage Advice</li>
                        <li><i class=\"fas fa-check-circle text-warning\"></i> First-Time Care Guide</li>
                        <li><i class=\"fas fa-check-circle text-warning\"></i> 24/7 Intelligent Chatbot</li>
                    </ul>
                    <a href=\"{{ url_for('pawbuddy_studio') }}\" class=\"btn btn-outline-custom btn-sm rounded-pill mt-auto fw-bold\">Open AI Studio</a>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- Featured Adoptable Pets Grid -->
<section class=\"py-5\">
    <div class=\"container\">
        <div class=\"d-flex flex-column flex-md-row justify-content-between align-items-md-center gap-3 mb-4\">
            <div>
                <span class=\"badge bg-coral-light text-coral-primary fw-bold px-3 py-1 rounded-pill\">Meet Your Next Best Friend</span>
                <h2 class=\"fw-bold mt-1 mb-0 display-6\">Adoptable Pets Waiting For You</h2>
            </div>
            <a href=\"{{ url_for('browse_pets') }}\" class=\"btn btn-outline-custom rounded-pill fw-bold\">
                View All Pets <i class=\"fas fa-arrow-right ms-1\"></i>
            </a>
        </div>

        <div class=\"row g-4\">
            {% for pet in featured_pets %}
                <div class=\"col-md-6 col-lg-3\">
                    <div class=\"pet-card-modern\">
                        <div class=\"pet-img-wrap\">
                            <img src=\"{{ pet.image_url }}\" alt=\"{{ pet.name }}\">
                            <span class=\"pet-tag-species\">{{ pet.species }}</span>
                            <span class=\"pet-tag-status status-{{ pet.status }}\">{{ pet.status }}</span>
                            <button class=\"btn-wishlist\" type=\"button\" title=\"Save to wishlist\"><i class=\"fas fa-heart\"></i></button>
                        </div>
                        <div class=\"pet-card-body\">
                            <h5 class=\"pet-name-title\">{{ pet.name }}</h5>
                            <div class=\"pet-meta-row\">
                                <span><i class=\"fas fa-tag text-primary me-1\"></i> {{ pet.breed }}</span>
                                <span>•</span>
                                <span>{{ pet.age_display }}</span>
                            </div>
                            <div class=\"d-flex gap-1 flex-wrap mb-3\">
                                <span class=\"pet-pill-badge pill-size\">{{ pet.size }}</span>
                                <span class=\"pet-pill-badge pill-vaccinated\"><i class=\"fas fa-syringe me-1\"></i> {{ pet.vaccination_status }}</span>
                            </div>
                            <div class=\"mt-auto d-flex gap-2\">
                                <a href=\"{{ url_for('pet_detail', pet_id=pet.id) }}\" class=\"btn btn-indigo btn-sm rounded-pill flex-grow-1 fw-bold\">Details</a>
                                <a href=\"{{ url_for('apply_adoption', pet_id=pet.id) }}\" class=\"btn btn-coral btn-sm rounded-pill px-3 fw-bold\">Adopt</a>
                            </div>
                        </div>
                    </div>
                </div>
            {% endfor %}
        </div>
    </div>
</section>

<!-- Emergency SOS Callout Banner -->
<section class=\"py-5\">
    <div class=\"container\">
        <div class=\"sos-banner-glow\">
            <div class=\"sos-radar-ring\"></div>
            <div class=\"row align-items-center position-relative z-2 g-4\">
                <div class=\"col-lg-8\">
                    <span class=\"badge bg-white text-danger fw-bold px-3 py-1 rounded-pill mb-3\">
                        <i class=\"fas fa-ambulance me-1\"></i> Rapid Response Animal Rescue
                    </span>
                    <h2 class=\"display-6 fw-bold text-white mb-2\">Found an Injured or Stranded Animal?</h2>
                    <p class=\"lead text-white-90 mb-0\" style=\"font-size: 1.1rem;\">
                        Submit a quick incident report with symptoms and landmark address. Our partner NGOs and veterinary ambulances will be notified immediately.
                    </p>
                </div>
                <div class=\"col-lg-4 text-lg-end\">
                    <a href=\"{{ url_for('report_rescue') }}\" class=\"btn btn-light btn-lg rounded-pill px-4 py-3 fw-bold text-danger shadow-lg\">
                        <i class=\"fas fa-bullhorn me-2\"></i> Report Emergency Now
                    </a>
                </div>
            </div>
        </div>
    </div>
</section>
{% endblock %}
"""

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(index_html)

print('Updated templates/index.html successfully!')
