import os

base_html = """<!DOCTYPE html>
<html lang=\"en\" data-theme=\"light\">
<head>
    <meta charset=\"UTF-8\">
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
    <title>{% block title %}PawConnect - Pet Adoption &amp; Rescue Portal{% endblock %}</title>
    <!-- Bootstrap 5.3.3 -->
    <link href=\"https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css\" rel=\"stylesheet\">
    <!-- FontAwesome 6.5.1 -->
    <link href=\"https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css\" rel=\"stylesheet\">
    <!-- Google Fonts -->
    <link rel=\"preconnect\" href=\"https://fonts.googleapis.com\">
    <link rel=\"preconnect\" href=\"https://fonts.gstatic.com\" crossorigin>
    <link href=\"https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Outfit:wght@400;500;600;700;800;900&family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap\" rel=\"stylesheet\">
    <!-- Custom Theme Stylesheet -->
    <link rel=\"stylesheet\" href=\"{{ url_for('static', filename='css/style.css') }}\">
    {% block extra_css %}{% endblock %}
</head>
<body>
    <!-- Top Glass Navigation Bar -->
    <nav class=\"navbar navbar-expand-lg header-glass-nav sticky-top py-3\">
        <div class=\"container\">
            <a class=\"navbar-brand py-0\" href=\"{{ url_for('index') }}\">
                <div class=\"brand-logo-wrap\">
                    <div class=\"brand-icon-box\">
                        <i class=\"fas fa-paw\"></i>
                    </div>
                    <span><span class=\"brand-text-paw\">Paw</span><span class=\"brand-text-connect\">Connect</span></span>
                </div>
            </a>
            
            <button class=\"navbar-toggler border-0 shadow-none\" type=\"button\" data-bs-toggle=\"collapse\" data-bs-target=\"#navbarMain\">
                <span class=\"navbar-toggler-icon\"></span>
            </button>

            <div class=\"collapse navbar-collapse\" id=\"navbarMain\">
                <ul class=\"navbar-nav me-auto mb-2 mb-lg-0 align-items-lg-center gap-1 gap-lg-1 ms-lg-3\">
                    <li class=\"nav-item\">
                        <a class=\"nav-link nav-link-modern {% if request.path == url_for('index') %}active{% endif %}\" href=\"{{ url_for('index') }}\">
                            <i class=\"fas fa-home\"></i> Home
                        </a>
                    </li>
                    <li class=\"nav-item\">
                        <a class=\"nav-link nav-link-modern {% if '/pets' in request.path %}active{% endif %}\" href=\"{{ url_for('browse_pets') }}\">
                            <i class=\"fas fa-dog text-primary\"></i> Browse Pets
                        </a>
                    </li>
                    <li class=\"nav-item\">
                        <a class=\"nav-link nav-link-modern {% if '/rescue' in request.path %}active{% endif %}\" href=\"{{ url_for('report_rescue') }}\">
                            <i class=\"fas fa-ambulance text-danger\"></i> Report Rescue
                        </a>
                    </li>
                    <li class=\"nav-item\">
                        <a class=\"nav-link nav-link-modern nav-ai-link {% if '/pawbuddy' in request.path %}active{% endif %}\" href=\"{{ url_for('pawbuddy_studio') }}\">
                            <i class=\"fas fa-robot text-warning\"></i> PawBuddy AI
                        </a>
                    </li>
                    <li class=\"nav-item dropdown\">
                        <a class=\"nav-link nav-link-modern dropdown-toggle\" href=\"#\" id=\"moreNavDropdown\" role=\"button\" data-bs-toggle=\"dropdown\">
                            <i class=\"fas fa-th-large\"></i> Explore
                        </a>
                        <ul class=\"dropdown-menu shadow-lg border-0 rounded-4 mt-2 p-2\">
                            <li><a class=\"dropdown-item rounded-3 py-2\" href=\"{{ url_for('shelters_map') }}\"><i class=\"fas fa-hospital me-2 text-success\"></i> Partner Shelters &amp; NGOs</a></li>
                            <li><a class=\"dropdown-item rounded-3 py-2\" href=\"{{ url_for('lost_found_list') }}\"><i class=\"fas fa-search-location me-2 text-warning\"></i> Lost &amp; Found Pets</a></li>
                            <li><a class=\"dropdown-item rounded-3 py-2\" href=\"{{ url_for('donate_page') }}\"><i class=\"fas fa-hand-holding-heart me-2 text-danger\"></i> Online Donations</a></li>
                            <li><hr class=\"dropdown-divider\"></li>
                            <li><a class=\"dropdown-item rounded-3 py-2\" href=\"{{ url_for('about_page') }}\"><i class=\"fas fa-info-circle me-2 text-primary\"></i> About PawConnect</a></li>
                        </ul>
                    </li>
                </ul>

                <!-- Right Action Bar & Controls -->
                <div class=\"d-flex align-items-center gap-2 mt-3 mt-lg-0\">
                    <!-- Sound FX Toggle Button -->
                    <button class=\"btn-sound-toggle\" id=\"sound-toggle-btn\" type=\"button\" title=\"Toggle Sound FX\">
                        <i class=\"fas fa-volume-mute text-muted\"></i>
                    </button>

                    <!-- Theme Mode Toggle Button -->
                    <button class=\"btn-theme-toggle\" id=\"theme-toggle-btn\" type=\"button\" title=\"Toggle Dark/Light Mode\">
                        <i class=\"fas fa-moon text-primary\"></i>
                    </button>

                    <!-- Emergency SOS Trigger Button -->
                    <a href=\"{{ url_for('report_rescue') }}\" class=\"btn-nav-sos\">
                        <i class=\"fas fa-exclamation-triangle\"></i> SOS Emergency
                    </a>

                    <!-- User Account / Auth Dropdown -->
                    {% if session.get('user_id') %}
                        <div class=\"dropdown\">
                            <button class=\"btn btn-outline-custom rounded-pill px-3 py-2 dropdown-toggle d-flex align-items-center gap-2\" type=\"button\" data-bs-toggle=\"dropdown\">
                                <i class=\"fas fa-user-circle text-primary fs-5\"></i>
                                <span class=\"fw-bold\">{{ session.get('user_name') }}</span>
                            </button>
                            <ul class=\"dropdown-menu dropdown-menu-end shadow-lg border-0 mt-2 rounded-4 p-2\">
                                <li><a class=\"dropdown-item rounded-3 py-2\" href=\"{{ url_for('user_profile') }}\"><i class=\"fas fa-user me-2 text-primary\"></i> My Profile &amp; Requests</a></li>
                                {% if session.get('user_role') in ['shelter', 'admin'] %}
                                    <li><a class=\"dropdown-item rounded-3 py-2 text-success fw-bold\" href=\"{{ url_for('shelter_dashboard') }}\"><i class=\"fas fa-chart-line me-2\"></i> Shelter Command Center</a></li>
                                    <li><a class=\"dropdown-item rounded-3 py-2\" href=\"{{ url_for('add_pet') }}\"><i class=\"fas fa-plus-circle me-2 text-warning\"></i> List a New Pet</a></li>
                                {% endif %}
                                <li><hr class=\"dropdown-divider\"></li>
                                <li><a class=\"dropdown-item rounded-3 py-2 text-danger fw-semibold\" href=\"{{ url_for('logout') }}\"><i class=\"fas fa-sign-out-alt me-2\"></i> Sign Out</a></li>
                            </ul>
                        </div>
                    {% else %}
                        <a href=\"{{ url_for('login') }}\" class=\"btn btn-outline-custom rounded-pill px-3 py-2\">Sign In</a>
                        <a href=\"{{ url_for('register') }}\" class=\"btn btn-coral rounded-pill px-4 py-2\">Sign Up</a>
                    {% endif %}
                </div>
            </div>
        </div>
    </nav>

    <!-- Flash Notifications Container -->
    <div class=\"container mt-3\">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                    <div class=\"alert alert-{{ category if category != 'error' else 'danger' }} alert-dismissible fade show shadow-sm border-0 rounded-4 d-flex align-items-center gap-2 p-3\" role=\"alert\">
                        <i class=\"fas {% if category == 'success' %}fa-check-circle text-success fs-5{% elif category == 'danger' or category == 'error' %}fa-exclamation-circle text-danger fs-5{% else %}fa-info-circle text-primary fs-5{% endif %}\"></i>
                        <span class=\"fw-semibold\">{{ message }}</span>
                        <button type=\"button\" class=\"btn-close ms-auto\" data-bs-dismiss=\"alert\"></button>
                    </div>
                {% endfor %}
            {% endif %}
        {% endwith %}
    </div>

    <!-- Main Dynamic Content Block -->
    <main class=\"flex-grow-1\">
        {% block content %}{% endblock %}
    </main>

    <!-- Floating PawBuddy AI Assistant Widget Button -->
    <div class=\"pawbuddy-bubble-btn\" id=\"pawbuddy-bubble\" title=\"Chat with PawBuddy AI Assistant\">
        <div class=\"pawbuddy-pulse-ring\"></div>
        <i class=\"fas fa-robot\"></i>
    </div>

    <!-- Floating PawBuddy AI Interactive Chat Window -->
    <div class=\"pawbuddy-chat-window\" id=\"pawbuddy-chat\">
        <div class=\"chat-header-modern\">
            <div class=\"d-flex align-items-center gap-2\">
                <div class=\"bg-white rounded-circle text-primary p-2 d-flex align-items-center justify-content-center\" style=\"width: 38px; height: 38px;\">
                    <i class=\"fas fa-paw\"></i>
                </div>
                <div>
                    <h6 class=\"mb-0 fw-bold\">PawBuddy AI Assistant</h6>
                    <small class=\"text-white-50\" style=\"font-size: 0.75rem;\">Adoption &amp; Rescue Intelligence</small>
                </div>
            </div>
            <button class=\"btn btn-sm text-white p-0 fs-5\" id=\"close-pawbuddy-chat\"><i class=\"fas fa-times\"></i></button>
        </div>

        <div class=\"chat-body-modern\" id=\"pawbuddy-messages\">
            <div class=\"chat-bubble chat-bubble-ai\">
                <div class=\"d-flex align-items-center gap-1 mb-1 text-primary fw-bold small\">
                    <i class=\"fas fa-robot\"></i> PawBuddy
                </div>
                Hello! I am <strong>PawBuddy</strong>, your intelligent adoption &amp; rescue assistant. How can I help you and our furry friends today?
            </div>
            
            <div class=\"d-flex flex-wrap gap-1 mt-1\">
                <button class=\"btn btn-sm btn-outline-primary rounded-pill prompt-chip small py-1 px-2\" data-prompt=\"Find my ideal pet match quiz\">🐶 Match Quiz</button>
                <button class=\"btn btn-sm btn-outline-danger rounded-pill prompt-chip small py-1 px-2\" data-prompt=\"Emergency injured stray first-aid\">🚨 Stray First-Aid</button>
                <button class=\"btn btn-sm btn-outline-success rounded-pill prompt-chip small py-1 px-2\" data-prompt=\"What are adoption requirements?\">📋 Adoption FAQs</button>
            </div>
        </div>

        <form class=\"chat-input-row\" id=\"pawbuddy-form\">
            <input type=\"text\" class=\"form-control form-control-sm rounded-pill border-0 bg-light px-3 py-2\" id=\"pawbuddy-input\" placeholder=\"Ask anything (e.g. puppy diet, rescue)...\" autocomplete=\"off\">
            <button class=\"btn btn-coral btn-sm rounded-circle p-2 d-flex align-items-center justify-content-center\" type=\"submit\" style=\"width: 36px; height: 36px;\">
                <i class=\"fas fa-paper-plane\"></i>
            </button>
        </form>
    </div>

    <!-- Modern Footer -->
    <footer class=\"footer-paw\">
        <div class=\"container\">
            <div class=\"row g-4 mb-5\">
                <div class=\"col-lg-4\">
                    <div class=\"brand-logo-wrap mb-3\">
                        <div class=\"brand-icon-box\" style=\"width: 38px; height: 38px; font-size: 1.1rem;\">
                            <i class=\"fas fa-paw\"></i>
                        </div>
                        <span><span class=\"brand-text-paw\">Paw</span><span class=\"brand-text-connect\">Connect</span></span>
                    </div>
                    <p class=\"small text-muted mb-3\">
                        A modern pet adoption and animal rescue platform bridging the gap between animals in distress, verified shelters, and loving adoptive families.
                    </p>
                    <div class=\"d-flex gap-2\">
                        <a href=\"#\" class=\"btn btn-sm btn-outline-custom rounded-circle p-2\" style=\"width: 36px; height: 36px;\"><i class=\"fab fa-instagram\"></i></a>
                        <a href=\"#\" class=\"btn btn-sm btn-outline-custom rounded-circle p-2\" style=\"width: 36px; height: 36px;\"><i class=\"fab fa-facebook\"></i></a>
                        <a href=\"#\" class=\"btn btn-sm btn-outline-custom rounded-circle p-2\" style=\"width: 36px; height: 36px;\"><i class=\"fab fa-x-twitter\"></i></a>
                        <a href=\"#\" class=\"btn btn-sm btn-outline-custom rounded-circle p-2\" style=\"width: 36px; height: 36px;\"><i class=\"fab fa-youtube\"></i></a>
                    </div>
                </div>

                <div class=\"col-6 col-lg-2\">
                    <h6 class=\"fw-bold text-dark mb-3\">Adoption</h6>
                    <ul class=\"list-unstyled small d-flex flex-column gap-2\">
                        <li><a href=\"{{ url_for('browse_pets') }}?species=Dog\">Adopt Dogs</a></li>
                        <li><a href=\"{{ url_for('browse_pets') }}?species=Cat\">Adopt Cats</a></li>
                        <li><a href=\"{{ url_for('browse_pets') }}?species=Rabbit\">Adopt Rabbits</a></li>
                        <li><a href=\"{{ url_for('pawbuddy_studio') }}\">AI Matchmaker Quiz</a></li>
                    </ul>
                </div>

                <div class=\"col-6 col-lg-2\">
                    <h6 class=\"fw-bold text-dark mb-3\">Rescue &amp; Shelters</h6>
                    <ul class=\"list-unstyled small d-flex flex-column gap-2\">
                        <li><a href=\"{{ url_for('report_rescue') }}\" class=\"text-danger fw-semibold\"><i class=\"fas fa-ambulance me-1\"></i> SOS Emergency Report</a></li>
                        <li><a href=\"{{ url_for('shelters_map') }}\">Partner Shelters Directory</a></li>
                        <li><a href=\"{{ url_for('lost_found_list') }}\">Lost &amp; Found Pets</a></li>
                        <li><a href=\"{{ url_for('donate_page') }}\">Support Animal Care</a></li>
                    </ul>
                </div>

                <div class=\"col-lg-4\">
                    <h6 class=\"fw-bold text-dark mb-3\">Academic Project Credits</h6>
                    <div class=\"p-3 bg-subtle rounded-4 border small\">
                        <p class=\"mb-1 fw-bold text-primary\"><i class=\"fas fa-university me-1\"></i> Amity University Maharashtra, Mumbai</p>
                        <p class=\"mb-1 text-muted\">Amity School of Engineering and Technology</p>
                        <p class=\"mb-0 text-muted\">Department of Computer Science and Engineering</p>
                    </div>
                    <div class=\"mt-3 small text-muted\">
                        <i class=\"fas fa-heart text-danger me-1\"></i> <em>Every Paw Deserves a Safe Home.</em>
                    </div>
                </div>
            </div>

            <div class=\"border-top pt-4 text-center small text-muted\">
                <p class=\"mb-0\">&copy; 2026 PawConnect Portal. Developed for Animal Welfare &amp; Community Care.</p>
            </div>
        </div>
    </footer>

    <!-- Bootstrap 5 JS Bundle -->
    <script src=\"https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js\"></script>
    <!-- Canvas Confetti CDN -->
    <script src=\"https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.3/dist/confetti.browser.min.js\"></script>
    <!-- Custom JS Scripts -->
    <script src=\"{{ url_for('static', filename='js/main.js') }}\"></script>
    <script src=\"{{ url_for('static', filename='js/pawbuddy.js') }}\"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
"""

with open('templates/base.html', 'w', encoding='utf-8') as f:
    f.write(base_html)

print('Updated templates/base.html successfully!')
