import os

css_code = """/* ==========================================================================
   PAWCONNECT - CRAZY VIBRANT UI DESIGN SYSTEM
   Color Harmonies: Coral Sunrise, Electric Indigo, Fresh Mint, Honey Gold & Aurora Violet
   ========================================================================== */

@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Outfit:wght@400;500;600;700;800;900&family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap');

:root {
    /* Brand Color Palette */
    --coral-primary: #FF5E62;
    --coral-secondary: #FF8E53;
    --coral-light: #FFF0ED;
    --coral-glow: rgba(255, 94, 98, 0.35);

    --indigo-primary: #6366F1;
    --indigo-dark: #4F46E5;
    --indigo-light: #EEF2FF;
    --indigo-glow: rgba(99, 102, 241, 0.35);

    --emerald-primary: #10B981;
    --emerald-dark: #059669;
    --emerald-light: #ECFDF5;
    --emerald-glow: rgba(16, 185, 129, 0.3);

    --amber-primary: #F59E0B;
    --amber-dark: #D97706;
    --amber-light: #FEF3C7;
    --amber-glow: rgba(245, 158, 11, 0.3);

    --rose-sos: #F43F5E;
    --rose-dark: #E11D48;
    --rose-light: #FFE4E6;
    --rose-glow: rgba(244, 63, 94, 0.4);

    --violet-ai: #8B5CF6;
    --violet-dark: #7C3AED;
    --violet-light: #F5F3FF;
    --violet-glow: rgba(139, 92, 246, 0.35);

    /* Gradients */
    --gradient-hero: linear-gradient(135deg, #FF5E62 0%, #FF8E53 35%, #8B5CF6 75%, #6366F1 100%);
    --gradient-coral: linear-gradient(135deg, #FF5E62 0%, #FF9966 100%);
    --gradient-indigo: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%);
    --gradient-emerald: linear-gradient(135deg, #10B981 0%, #059669 100%);
    --gradient-amber: linear-gradient(135deg, #F59E0B 0%, #FBBF24 100%);
    --gradient-sos: linear-gradient(135deg, #F43F5E 0%, #E11D48 100%);
    --gradient-ai: linear-gradient(135deg, #8B5CF6 0%, #EC4899 50%, #F59E0B 100%);
    --gradient-glass: linear-gradient(135deg, rgba(255, 255, 255, 0.9) 0%, rgba(255, 255, 255, 0.7) 100%);

    /* Theme Surfaces & Tokens */
    --bg-body: #F8FAFD;
    --bg-surface: #FFFFFF;
    --bg-surface-elevated: #FFFFFF;
    --bg-subtle: #F1F5F9;
    --bg-glass: rgba(255, 255, 255, 0.88);
    --border-glass: rgba(255, 255, 255, 0.7);
    --border-subtle: #E2E8F0;
    --border-strong: #CBD5E1;

    --text-main: #0F172A;
    --text-muted: #64748B;
    --text-light: #94A3B8;

    /* Shadow Hierarchy */
    --shadow-xs: 0 1px 3px rgba(0, 0, 0, 0.05);
    --shadow-sm: 0 4px 12px -2px rgba(15, 23, 42, 0.06);
    --shadow-md: 0 10px 25px -5px rgba(15, 23, 42, 0.08), 0 8px 10px -6px rgba(15, 23, 42, 0.04);
    --shadow-lg: 0 20px 35px -8px rgba(15, 23, 42, 0.12), 0 10px 15px -5px rgba(15, 23, 42, 0.05);
    --shadow-hover: 0 25px 45px -10px rgba(99, 102, 241, 0.2);
    --shadow-coral: 0 15px 30px -8px var(--coral-glow);
    --shadow-indigo: 0 15px 30px -8px var(--indigo-glow);
    --shadow-sos: 0 15px 30px -8px var(--rose-glow);

    /* Radii */
    --radius-sm: 10px;
    --radius-md: 16px;
    --radius-lg: 24px;
    --radius-xl: 32px;
    --radius-full: 9999px;
}

[data-theme="dark"] {
    --bg-body: #0B0F19;
    --bg-surface: #131B2E;
    --bg-surface-elevated: #1B2640;
    --bg-subtle: #1E293B;
    --bg-glass: rgba(19, 27, 46, 0.92);
    --border-glass: rgba(255, 255, 255, 0.12);
    --border-subtle: #2A3854;
    --border-strong: #3B4D71;

    --text-main: #F8FAFC;
    --text-muted: #94A3B8;
    --text-light: #64748B;

    --shadow-sm: 0 4px 12px -2px rgba(0, 0, 0, 0.35);
    --shadow-md: 0 10px 25px -5px rgba(0, 0, 0, 0.45);
    --shadow-lg: 0 20px 35px -8px rgba(0, 0, 0, 0.55);
    --shadow-hover: 0 25px 45px -10px rgba(99, 102, 241, 0.4);

    --coral-light: rgba(255, 94, 98, 0.18);
    --indigo-light: rgba(99, 102, 241, 0.18);
    --emerald-light: rgba(16, 185, 129, 0.18);
    --amber-light: rgba(245, 158, 11, 0.18);
    --rose-light: rgba(244, 63, 94, 0.18);
    --violet-light: rgba(139, 92, 246, 0.18);
}

*, *::before, *::after {
    box-sizing: border-box;
}

body {
    font-family: 'Plus Jakarta Sans', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: var(--text-main);
    background-color: var(--bg-body);
    background-image: 
        radial-gradient(at 0% 0%, rgba(255, 94, 98, 0.06) 0px, transparent 50%),
        radial-gradient(at 100% 0%, rgba(99, 102, 241, 0.06) 0px, transparent 50%),
        radial-gradient(at 50% 100%, rgba(16, 185, 129, 0.05) 0px, transparent 50%);
    background-attachment: fixed;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    overflow-x: hidden;
    transition: background-color 0.3s ease, color 0.3s ease;
}

h1, h2, h3, h4, h5, h6 {
    font-family: 'Outfit', 'Plus Jakarta Sans', sans-serif;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--text-main);
}

a {
    text-decoration: none;
    transition: all 0.2s ease;
}

/* Gradients text */
.gradient-text-coral {
    background: var(--gradient-coral);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.gradient-text-indigo {
    background: var(--gradient-indigo);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.gradient-text-ai {
    background: var(--gradient-ai);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.gradient-text-hero {
    background: linear-gradient(135deg, #FFFFFF 0%, #FFF0ED 60%, #FEF3C7 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Glass Header Navigation */
.header-glass-nav {
    background: var(--bg-glass);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border-bottom: 1px solid var(--border-glass);
    transition: all 0.3s ease;
    z-index: 1040;
}

.brand-logo-wrap {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    font-family: 'Fredoka', cursive, sans-serif;
    font-weight: 700;
    font-size: 1.5rem;
    letter-spacing: -0.01em;
}

.brand-icon-box {
    width: 44px;
    height: 44px;
    border-radius: 14px;
    background: var(--gradient-coral);
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
    box-shadow: var(--shadow-coral);
    position: relative;
    overflow: hidden;
}

.brand-icon-box::after {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: linear-gradient(60deg, transparent, rgba(255, 255, 255, 0.4), transparent);
    transform: rotate(30deg);
    animation: shimmerLogo 4s infinite;
}

@keyframes shimmerLogo {
    0% { transform: translateX(-100%) rotate(30deg); }
    30%, 100% { transform: translateX(100%) rotate(30deg); }
}

.brand-text-paw { color: var(--coral-primary); }
.brand-text-connect { color: var(--indigo-primary); }

.nav-link-modern {
    color: var(--text-main) !important;
    font-weight: 600;
    font-size: 0.93rem;
    padding: 0.52rem 1.15rem !important;
    border-radius: var(--radius-full);
    transition: all 0.2s ease;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
}

.nav-link-modern:hover {
    color: var(--coral-primary) !important;
    background: var(--coral-light);
    transform: translateY(-1px);
}

.nav-link-modern.active {
    color: #ffffff !important;
    background: var(--gradient-coral) !important;
    box-shadow: var(--shadow-coral);
}

.nav-link-modern.nav-ai-link.active {
    background: var(--gradient-ai) !important;
    box-shadow: var(--shadow-indigo);
}

.btn-nav-sos {
    background: var(--gradient-sos);
    color: #ffffff !important;
    font-weight: 700;
    font-size: 0.92rem;
    border-radius: var(--radius-full);
    padding: 0.52rem 1.25rem;
    box-shadow: var(--shadow-sos);
    border: none;
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    position: relative;
    overflow: hidden;
    animation: sosPulse 2.2s infinite;
}

@keyframes sosPulse {
    0% { box-shadow: 0 0 0 0 rgba(244, 63, 94, 0.6); }
    70% { box-shadow: 0 0 0 12px rgba(244, 63, 94, 0); }
    100% { box-shadow: 0 0 0 0 rgba(244, 63, 94, 0); }
}

.btn-theme-toggle, .btn-sound-toggle {
    width: 40px;
    height: 40px;
    border-radius: var(--radius-full);
    background: var(--bg-subtle);
    border: 1px solid var(--border-subtle);
    color: var(--text-main);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.2s ease;
}

.btn-theme-toggle:hover, .btn-sound-toggle:hover {
    background: var(--indigo-light);
    color: var(--indigo-primary);
    transform: scale(1.08);
}

/* Hero Section */
.hero-wrapper {
    max-width: 1400px;
    margin: 0.5rem auto 1.5rem;
    padding: 0 1rem;
}

.hero-card-container {
    background: var(--gradient-hero);
    background-size: 200% 200%;
    animation: gradientMove 12s ease infinite;
    border-radius: var(--radius-xl);
    padding: 4rem 2.5rem 5.5rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 25px 60px -15px rgba(255, 94, 98, 0.4), 0 15px 30px -10px rgba(99, 102, 241, 0.3);
    color: #ffffff;
}

@keyframes gradientMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.hero-badge-pill {
    background: rgba(255, 255, 255, 0.22);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.4);
    color: #ffffff;
    font-weight: 700;
    font-size: 0.88rem;
    padding: 0.45rem 1.15rem;
    border-radius: var(--radius-full);
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.hero-main-title {
    font-size: clamp(2.4rem, 5.2vw, 3.9rem);
    font-weight: 900;
    line-height: 1.15;
    letter-spacing: -0.03em;
    text-shadow: 0 3px 20px rgba(0, 0, 0, 0.15);
}

.hero-subtitle {
    font-size: clamp(1rem, 2vw, 1.22rem);
    line-height: 1.65;
    color: rgba(255, 255, 255, 0.94);
    max-width: 580px;
    font-weight: 400;
}

.btn-hero-primary {
    background: #ffffff;
    color: var(--coral-primary) !important;
    font-weight: 800;
    font-size: 1.05rem;
    padding: 0.85rem 1.85rem;
    border-radius: var(--radius-full);
    box-shadow: 0 10px 25px -3px rgba(0, 0, 0, 0.2);
    border: 2px solid #ffffff;
    transition: all 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
}

.btn-hero-primary:hover {
    transform: translateY(-3px) scale(1.03);
    background: #ffffff;
    color: var(--coral-secondary) !important;
    box-shadow: 0 15px 35px -5px rgba(0, 0, 0, 0.3);
}

.btn-hero-secondary {
    background: rgba(255, 255, 255, 0.18);
    backdrop-filter: blur(12px);
    border: 2px solid rgba(255, 255, 255, 0.6);
    color: #ffffff !important;
    font-weight: 700;
    font-size: 1.02rem;
    padding: 0.85rem 1.65rem;
    border-radius: var(--radius-full);
    transition: all 0.25s ease;
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
}

.btn-hero-secondary:hover {
    background: #ffffff;
    color: var(--rose-sos) !important;
    transform: translateY(-3px);
    box-shadow: 0 12px 25px rgba(0, 0, 0, 0.2);
}

.btn-hero-ai {
    background: linear-gradient(135deg, #FFE4E6 0%, #EDE9FE 100%);
    color: var(--violet-dark) !important;
    font-weight: 800;
    font-size: 0.95rem;
    padding: 0.65rem 1.35rem;
    border-radius: var(--radius-full);
    border: 1.5px solid rgba(255, 255, 255, 0.8);
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.12);
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    transition: all 0.2s ease;
}

.btn-hero-ai:hover {
    transform: translateY(-2px);
    background: #ffffff;
    box-shadow: 0 10px 22px rgba(0, 0, 0, 0.2);
}

.hero-visual-box {
    position: relative;
    display: inline-block;
}

.hero-main-img {
    border-radius: 28px;
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.4);
    border: 6px solid rgba(255, 255, 255, 0.35);
    max-height: 430px;
    object-fit: cover;
    transition: transform 0.4s ease;
}

.hero-main-img:hover {
    transform: scale(1.02);
}

.floating-badge {
    position: absolute;
    background: var(--bg-glass);
    backdrop-filter: blur(14px);
    border: 1.5px solid var(--border-glass);
    padding: 0.65rem 1.1rem;
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-lg);
    display: flex;
    align-items: center;
    gap: 0.65rem;
    animation: floatAnim 4s ease-in-out infinite;
    z-index: 5;
}

.floating-badge-1 {
    top: 8%;
    left: -12%;
    animation-delay: 0s;
}

.floating-badge-2 {
    bottom: 6%;
    right: -10%;
    animation-delay: 2s;
}

@keyframes floatAnim {
    0%, 100% { transform: translateY(0px) rotate(0deg); }
    50% { transform: translateY(-12px) rotate(1deg); }
}

.badge-icon-square {
    width: 38px;
    height: 38px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
    color: #ffffff;
}

.hero-deco-paw {
    position: absolute;
    font-size: 22rem;
    color: rgba(255, 255, 255, 0.07);
    right: -3rem;
    bottom: -6rem;
    transform: rotate(-25deg);
    pointer-events: none;
}

/* Stats impact card */
.impact-stats-wrapper {
    margin-top: -55px;
    position: relative;
    z-index: 20;
}

.stats-card-glass {
    background: var(--bg-surface);
    border-radius: var(--radius-lg);
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-lg);
    padding: 1.6rem 2rem;
    transition: transform 0.3s ease;
}

.stats-item {
    display: flex;
    align-items: center;
    gap: 1.1rem;
}

.stats-icon-circle {
    width: 58px;
    height: 58px;
    border-radius: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.45rem;
    color: #ffffff;
    flex-shrink: 0;
}

.icon-circle-coral { background: var(--gradient-coral); box-shadow: var(--shadow-coral); }
.icon-circle-emerald { background: var(--gradient-emerald); box-shadow: 0 8px 20px -4px var(--emerald-glow); }
.icon-circle-sos { background: var(--gradient-sos); box-shadow: var(--shadow-sos); }
.icon-circle-amber { background: var(--gradient-amber); box-shadow: 0 8px 20px -4px var(--amber-glow); }

.stats-number {
    font-size: 1.85rem;
    font-weight: 900;
    line-height: 1;
    font-family: 'Outfit', sans-serif;
}

.stats-title {
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--text-muted);
    margin-top: 0.25rem;
}

/* Feature cards */
.feature-card-glow {
    background: var(--bg-surface);
    border-radius: var(--radius-lg);
    border: 1px solid var(--border-subtle);
    padding: 2rem 1.8rem;
    transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
    position: relative;
    overflow: hidden;
    height: 100%;
    display: flex;
    flex-direction: column;
}

.feature-card-glow::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 5px;
    background: var(--gradient-coral);
    transition: height 0.3s ease;
}

.feature-card-glow:hover {
    transform: translateY(-8px);
    box-shadow: var(--shadow-hover);
    border-color: var(--border-strong);
}

.feature-card-glow:hover::before {
    height: 7px;
}

.card-theme-user::before { background: var(--gradient-indigo); }
.card-theme-adopt::before { background: var(--gradient-coral); }
.card-theme-rescue::before { background: var(--gradient-sos); }
.card-theme-ai::before { background: var(--gradient-ai); }

.module-icon-wrap {
    width: 60px;
    height: 60px;
    border-radius: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.6rem;
    margin-bottom: 1.4rem;
}

.module-icon-user { background: var(--indigo-light); color: var(--indigo-primary); }
.module-icon-adopt { background: var(--coral-light); color: var(--coral-primary); }
.module-icon-rescue { background: var(--rose-light); color: var(--rose-sos); }
.module-icon-ai { background: var(--violet-light); color: var(--violet-ai); }

.feature-list {
    list-style: none;
    padding: 0;
    margin: 0 0 1.5rem 0;
    display: flex;
    flex-direction: column;
    gap: 0.65rem;
}

.feature-list li {
    font-size: 0.9rem;
    color: var(--text-muted);
    display: flex;
    align-items: center;
    gap: 0.55rem;
}

/* Pet Cards */
.pet-card-modern {
    background: var(--bg-surface);
    border-radius: var(--radius-lg);
    border: 1px solid var(--border-subtle);
    overflow: hidden;
    transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
    display: flex;
    flex-direction: column;
    position: relative;
    height: 100%;
}

.pet-card-modern:hover {
    transform: translateY(-8px) scale(1.01);
    box-shadow: var(--shadow-lg);
    border-color: rgba(99, 102, 241, 0.3);
}

.pet-img-wrap {
    position: relative;
    height: 230px;
    overflow: hidden;
    background: var(--bg-subtle);
}

.pet-img-wrap img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
}

.pet-card-modern:hover .pet-img-wrap img {
    transform: scale(1.08);
}

.pet-tag-species {
    position: absolute;
    top: 14px;
    left: 14px;
    background: var(--bg-glass);
    backdrop-filter: blur(8px);
    color: var(--text-main);
    font-weight: 700;
    font-size: 0.78rem;
    padding: 0.3rem 0.85rem;
    border-radius: var(--radius-full);
    box-shadow: var(--shadow-xs);
}

.pet-tag-status {
    position: absolute;
    bottom: 14px;
    left: 14px;
    font-weight: 800;
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    padding: 0.32rem 0.85rem;
    border-radius: var(--radius-full);
    box-shadow: var(--shadow-xs);
}

.status-available { background: var(--emerald-primary); color: #ffffff; }
.status-adopted { background: var(--indigo-primary); color: #ffffff; }
.status-foster { background: var(--amber-primary); color: #ffffff; }
.status-urgent { background: var(--rose-sos); color: #ffffff; }

.btn-wishlist {
    position: absolute;
    top: 14px;
    right: 14px;
    width: 38px;
    height: 38px;
    border-radius: var(--radius-full);
    background: var(--bg-glass);
    backdrop-filter: blur(8px);
    border: none;
    color: #94A3B8;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
    cursor: pointer;
    transition: all 0.2s cubic-bezier(0.34, 1.56, 0.64, 1);
    box-shadow: var(--shadow-sm);
}

.btn-wishlist:hover, .btn-wishlist.active {
    color: var(--rose-sos);
    transform: scale(1.18);
    background: #ffffff;
}

.pet-card-body {
    padding: 1.4rem;
    display: flex;
    flex-direction: column;
    flex-grow: 1;
}

.pet-name-title {
    font-size: 1.25rem;
    font-weight: 800;
    margin-bottom: 0.2rem;
}

.pet-meta-row {
    font-size: 0.86rem;
    color: var(--text-muted);
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.85rem;
}

.pet-pill-badge {
    font-size: 0.75rem;
    font-weight: 700;
    padding: 0.25rem 0.65rem;
    border-radius: var(--radius-full);
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
}

.pill-vaccinated { background: var(--emerald-light); color: var(--emerald-dark); }
.pill-size { background: var(--indigo-light); color: var(--indigo-dark); }
.pill-age { background: var(--amber-light); color: var(--amber-dark); }

/* Transformation Slider */
.transformation-slider-wrap {
    position: relative;
    width: 100%;
    max-width: 720px;
    height: 380px;
    border-radius: var(--radius-lg);
    overflow: hidden;
    margin: 0 auto;
    box-shadow: var(--shadow-lg);
    border: 4px solid var(--bg-surface);
    user-select: none;
}

.slider-img {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.slider-img-after { z-index: 1; }

.slider-img-before-wrap {
    position: absolute;
    top: 0;
    left: 0;
    width: 50%;
    height: 100%;
    overflow: hidden;
    z-index: 2;
}

.slider-img-before {
    width: 720px;
    height: 380px;
    object-fit: cover;
}

.slider-handle {
    position: absolute;
    top: 0;
    bottom: 0;
    left: 50%;
    width: 4px;
    background: #ffffff;
    z-index: 3;
    cursor: ew-resize;
    box-shadow: 0 0 12px rgba(0, 0, 0, 0.4);
}

.slider-handle-button {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: var(--gradient-coral);
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    border: 3px solid #ffffff;
}

.slider-badge-label {
    position: absolute;
    top: 16px;
    padding: 0.35rem 0.95rem;
    border-radius: var(--radius-full);
    font-weight: 800;
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    z-index: 4;
}

.badge-before { left: 16px; background: rgba(244, 63, 94, 0.9); color: #ffffff; }
.badge-after { right: 16px; background: rgba(16, 185, 129, 0.95); color: #ffffff; }

/* SOS Banner & Timelines */
.sos-banner-glow {
    background: var(--gradient-sos);
    border-radius: var(--radius-xl);
    padding: 3.5rem 2.5rem;
    color: #ffffff;
    position: relative;
    overflow: hidden;
    box-shadow: var(--shadow-sos);
}

.sos-radar-ring {
    position: absolute;
    width: 320px;
    height: 320px;
    border-radius: 50%;
    border: 2px solid rgba(255, 255, 255, 0.2);
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    animation: radarRipple 3s infinite linear;
}

@keyframes radarRipple {
    0% { transform: translate(-50%, -50%) scale(0.6); opacity: 0.8; }
    100% { transform: translate(-50%, -50%) scale(1.6); opacity: 0; }
}

.timeline-stepper {
    display: flex;
    justify-content: space-between;
    position: relative;
    margin: 2.5rem 0;
}

.timeline-stepper::before {
    content: '';
    position: absolute;
    top: 24px;
    left: 40px;
    right: 40px;
    height: 4px;
    background: var(--border-subtle);
    z-index: 1;
}

.timeline-stepper-progress {
    position: absolute;
    top: 24px;
    left: 40px;
    height: 4px;
    background: var(--gradient-coral);
    z-index: 2;
    transition: width 0.4s ease;
}

.step-node {
    position: relative;
    z-index: 3;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    width: 140px;
}

.step-circle {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: var(--bg-surface);
    border: 3px solid var(--border-subtle);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
    color: var(--text-muted);
    font-weight: 700;
    transition: all 0.3s ease;
}

.step-node.completed .step-circle {
    background: var(--emerald-primary);
    border-color: var(--emerald-primary);
    color: #ffffff;
    box-shadow: 0 4px 12px var(--emerald-glow);
}

.step-node.active .step-circle {
    background: var(--gradient-coral);
    border-color: #ffffff;
    color: #ffffff;
    box-shadow: var(--shadow-coral);
    transform: scale(1.15);
}

.step-label {
    margin-top: 0.75rem;
    font-size: 0.82rem;
    font-weight: 700;
    color: var(--text-main);
}

/* PawBuddy Floating Bot & Chat */
.pawbuddy-bubble-btn {
    position: fixed;
    bottom: 28px;
    right: 28px;
    width: 64px;
    height: 64px;
    border-radius: 50%;
    background: var(--gradient-ai);
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.85rem;
    box-shadow: 0 10px 30px rgba(139, 92, 246, 0.45);
    cursor: pointer;
    z-index: 1050;
    transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
    animation: pawBounce 3s infinite;
}

@keyframes pawBounce {
    0%, 100% { transform: translateY(0) scale(1); }
    50% { transform: translateY(-8px) scale(1.05); }
}

.pawbuddy-bubble-btn:hover {
    transform: scale(1.15) rotate(10deg);
    box-shadow: 0 15px 35px rgba(139, 92, 246, 0.6);
}

.pawbuddy-chat-window {
    position: fixed;
    bottom: 102px;
    right: 28px;
    width: 390px;
    height: 560px;
    background: var(--bg-surface);
    border-radius: var(--radius-lg);
    box-shadow: 0 25px 60px -10px rgba(15, 23, 42, 0.35);
    border: 1px solid var(--border-subtle);
    display: flex;
    flex-direction: column;
    z-index: 1050;
    overflow: hidden;
    transform: scale(0.85) translateY(20px);
    opacity: 0;
    pointer-events: none;
    transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.pawbuddy-chat-window.open {
    transform: scale(1) translateY(0);
    opacity: 1;
    pointer-events: auto;
}

.chat-header-modern {
    background: var(--gradient-ai);
    padding: 1.1rem 1.4rem;
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.chat-body-modern {
    flex-grow: 1;
    padding: 1.2rem;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 1rem;
    background: var(--bg-body);
}

.chat-bubble {
    max-width: 84%;
    padding: 0.85rem 1.15rem;
    border-radius: 18px;
    font-size: 0.9rem;
    line-height: 1.5;
    position: relative;
    animation: fadeIn 0.25s ease;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(6px); }
    to { opacity: 1; transform: translateY(0); }
}

.chat-bubble-ai {
    background: var(--bg-surface);
    color: var(--text-main);
    border-bottom-left-radius: 4px;
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-xs);
    align-self: flex-start;
}

.chat-bubble-user {
    background: var(--gradient-indigo);
    color: #ffffff;
    border-bottom-right-radius: 4px;
    box-shadow: var(--shadow-sm);
    align-self: flex-end;
}

.chat-input-row {
    padding: 0.85rem 1rem;
    background: var(--bg-surface);
    border-top: 1px solid var(--border-subtle);
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* Button & Cards Styles */
.btn-coral {
    background: var(--gradient-coral);
    color: #ffffff !important;
    font-weight: 700;
    border-radius: var(--radius-full);
    padding: 0.6rem 1.4rem;
    border: none;
    box-shadow: var(--shadow-coral);
    transition: all 0.2s ease;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
}

.btn-coral:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 25px var(--coral-glow);
}

.btn-indigo {
    background: var(--gradient-indigo);
    color: #ffffff !important;
    font-weight: 700;
    border-radius: var(--radius-full);
    padding: 0.6rem 1.4rem;
    border: none;
    box-shadow: var(--shadow-indigo);
    transition: all 0.2s ease;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
}

.btn-indigo:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 25px var(--indigo-glow);
}

.btn-emerald {
    background: var(--gradient-emerald);
    color: #ffffff !important;
    font-weight: 700;
    border-radius: var(--radius-full);
    padding: 0.6rem 1.4rem;
    border: none;
    box-shadow: 0 6px 18px var(--emerald-glow);
    transition: all 0.2s ease;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
}

.btn-emerald:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 25px var(--emerald-glow);
}

.btn-outline-custom {
    background: transparent;
    border: 2px solid var(--border-strong);
    color: var(--text-main);
    font-weight: 700;
    border-radius: var(--radius-full);
    padding: 0.55rem 1.35rem;
    transition: all 0.2s ease;
}

.btn-outline-custom:hover {
    border-color: var(--coral-primary);
    color: var(--coral-primary);
    background: var(--coral-light);
}

.card-custom {
    background: var(--bg-surface);
    border-radius: var(--radius-lg);
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-sm);
    transition: all 0.3s ease;
}

.card-custom:hover {
    box-shadow: var(--shadow-md);
}

.footer-paw {
    background: var(--bg-surface);
    border-top: 1px solid var(--border-subtle);
    color: var(--text-muted);
    padding: 4rem 0 2rem;
    margin-top: auto;
}

.footer-paw a {
    color: var(--text-muted);
}

.footer-paw a:hover {
    color: var(--coral-primary);
}

/* Quiz progress & traits */
.trait-bar-wrap {
    background: var(--bg-subtle);
    border-radius: var(--radius-full);
    height: 10px;
    overflow: hidden;
}

.trait-bar-fill {
    height: 100%;
    border-radius: var(--radius-full);
    background: var(--gradient-coral);
    transition: width 0.6s ease;
}

@media (max-width: 991px) {
    .hero-card-container {
        padding: 3rem 1.5rem 4rem;
    }
    .floating-badge {
        position: static;
        margin-top: 1rem;
        display: inline-flex;
    }
    .pawbuddy-chat-window {
        right: 12px;
        left: 12px;
        width: auto;
        bottom: 95px;
    }
    .stats-item {
        justify-content: center;
    }
}
"""

with open('static/css/style.css', 'w', encoding='utf-8') as f:
    f.write(css_code)

print('Updated static/css/style.css!')
