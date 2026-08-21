import os

main_js_code = """/* ==========================================================================
   PawConnect - Interactive Main Scripts & Audio Engine
   ========================================================================== */

// 1. Web Audio API Sound Synthesizer (Zero external audio file dependencies)
class PawAudioEngine {
    constructor() {
        this.ctx = null;
        this.enabled = localStorage.getItem('paw_sound_enabled') === 'true';
    }

    init() {
        if (!this.ctx) {
            const AudioContext = window.AudioContext || window.webkitAudioContext;
            if (AudioContext) {
                this.ctx = new AudioContext();
            }
        }
        if (this.ctx && this.ctx.state === 'suspended') {
            this.ctx.resume();
        }
    }

    toggle() {
        this.enabled = !this.enabled;
        localStorage.setItem('paw_sound_enabled', this.enabled ? 'true' : 'false');
        if (this.enabled) {
            this.init();
            this.playBloop();
        }
        return this.enabled;
    }

    playBloop(freq = 520) {
        if (!this.enabled) return;
        this.init();
        if (!this.ctx) return;
        try {
            const osc = this.ctx.createOscillator();
            const gain = this.ctx.createGain();
            osc.type = 'sine';
            osc.frequency.setValueAtTime(freq, this.ctx.currentTime);
            osc.frequency.exponentialRampToValueAtTime(freq * 1.5, this.ctx.currentTime + 0.08);

            gain.gain.setValueAtTime(0.15, this.ctx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.001, this.ctx.currentTime + 0.12);

            osc.connect(gain);
            gain.connect(this.ctx.destination);
            osc.start();
            osc.stop(this.ctx.currentTime + 0.12);
        } catch (e) { }
    }

    playPurr() {
        if (!this.enabled) return;
        this.init();
        if (!this.ctx) return;
        try {
            const osc = this.ctx.createOscillator();
            const gain = this.ctx.createGain();
            osc.type = 'triangle';
            osc.frequency.setValueAtTime(80, this.ctx.currentTime);
            osc.frequency.linearRampToValueAtTime(140, this.ctx.currentTime + 0.15);

            gain.gain.setValueAtTime(0.2, this.ctx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.001, this.ctx.currentTime + 0.25);

            osc.connect(gain);
            gain.connect(this.ctx.destination);
            osc.start();
            osc.stop(this.ctx.currentTime + 0.25);
        } catch (e) { }
    }

    playCelebrationChime() {
        if (!this.enabled) return;
        this.init();
        if (!this.ctx) return;
        const notes = [523.25, 659.25, 783.99, 1046.50]; // C5, E5, G5, C6
        notes.forEach((freq, idx) => {
            setTimeout(() => {
                try {
                    const osc = this.ctx.createOscillator();
                    const gain = this.ctx.createGain();
                    osc.type = 'sine';
                    osc.frequency.setValueAtTime(freq, this.ctx.currentTime);
                    gain.gain.setValueAtTime(0.18, this.ctx.currentTime);
                    gain.gain.exponentialRampToValueAtTime(0.001, this.ctx.currentTime + 0.35);
                    osc.connect(gain);
                    gain.connect(this.ctx.destination);
                    osc.start();
                    osc.stop(this.ctx.currentTime + 0.35);
                } catch (e) { }
            }, idx * 90);
        });
    }
}

const pawAudio = new PawAudioEngine();

// 2. DOM Initialization
document.addEventListener('DOMContentLoaded', () => {
    // Theme Management
    const themeToggleBtn = document.getElementById('theme-toggle-btn');
    const currentTheme = localStorage.getItem('paw_theme') || 'light';
    document.documentElement.setAttribute('data-theme', currentTheme);
    updateThemeIcon(currentTheme);

    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', () => {
            const activeTheme = document.documentElement.getAttribute('data-theme') || 'light';
            const newTheme = activeTheme === 'dark' ? 'light' : 'dark';
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('paw_theme', newTheme);
            updateThemeIcon(newTheme);
            pawAudio.playBloop(600);
        });
    }

    function updateThemeIcon(theme) {
        if (!themeToggleBtn) return;
        themeToggleBtn.innerHTML = theme === 'dark' 
            ? '<i class=\"fas fa-sun text-warning\"></i>' 
            : '<i class=\"fas fa-moon text-primary\"></i>';
        themeToggleBtn.title = theme === 'dark' ? 'Switch to Sunbeam Mode' : 'Switch to Midnight Paw Mode';
    }

    // Sound Toggle Management
    const soundToggleBtn = document.getElementById('sound-toggle-btn');
    if (soundToggleBtn) {
        updateSoundIcon(pawAudio.enabled);
        soundToggleBtn.addEventListener('click', () => {
            const isEnabled = pawAudio.toggle();
            updateSoundIcon(isEnabled);
        });
    }

    function updateSoundIcon(enabled) {
        if (!soundToggleBtn) return;
        soundToggleBtn.innerHTML = enabled 
            ? '<i class=\"fas fa-volume-up text-success\"></i>' 
            : '<i class=\"fas fa-volume-mute text-muted\"></i>';
        soundToggleBtn.title = enabled ? 'Sound FX Enabled' : 'Sound FX Muted';
    }

    // Wishlist Favorite Button Hearts
    const wishlistBtns = document.querySelectorAll('.btn-wishlist');
    let wishlistCount = parseInt(localStorage.getItem('paw_wishlist_count') || '0', 10);
    const wishlistCountBadge = document.getElementById('wishlist-count-badge');
    if (wishlistCountBadge) wishlistCountBadge.innerText = wishlistCount;

    wishlistBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            btn.classList.toggle('active');
            const isActive = btn.classList.contains('active');
            pawAudio.playPurr();

            wishlistCount = Math.max(0, wishlistCount + (isActive ? 1 : -1));
            localStorage.setItem('paw_wishlist_count', wishlistCount);
            if (wishlistCountBadge) wishlistCountBadge.innerText = wishlistCount;

            // Spawn floating hearts
            spawnFloatingHeart(e.clientX, e.clientY);
        });
    });

    function spawnFloatingHeart(x, y) {
        const heart = document.createElement('div');
        heart.innerHTML = '❤️';
        heart.style.position = 'fixed';
        heart.style.left = ${x - 12}px;
        heart.style.top = ${y - 12}px;
        heart.style.fontSize = '1.4rem';
        heart.style.pointerEvents = 'none';
        heart.style.zIndex = '9999';
        heart.style.transition = 'all 0.8s cubic-bezier(0.25, 1, 0.5, 1)';
        document.body.appendChild(heart);

        requestAnimationFrame(() => {
            heart.style.transform = 	ranslate(px, -70px) scale(1.4);
            heart.style.opacity = '0';
        });

        setTimeout(() => heart.remove(), 850);
    }

    // Interactive Transformation Slider
    initTransformationSliders();

    // Stats Count Up Animation
    initCounterAnimation();

    // Interactive Confetti triggers on forms
    const adoptionForms = document.querySelectorAll('.adoption-confetti-form');
    adoptionForms.forEach(form => {
        form.addEventListener('submit', () => {
            triggerConfetti();
            pawAudio.playCelebrationChime();
        });
    });
});

// Interactive Transformation Slider Logic
function initTransformationSliders() {
    const sliderWraps = document.querySelectorAll('.transformation-slider-wrap');
    sliderWraps.forEach(wrap => {
        const beforeWrap = wrap.querySelector('.slider-img-before-wrap');
        const handle = wrap.querySelector('.slider-handle');
        if (!beforeWrap || !handle) return;

        let isDragging = false;

        const updatePosition = (clientX) => {
            const rect = wrap.getBoundingClientRect();
            let offsetX = clientX - rect.left;
            offsetX = Math.max(0, Math.min(offsetX, rect.width));
            const percentage = (offsetX / rect.width) * 100;

            beforeWrap.style.width = ${percentage}%;
            handle.style.left = ${percentage}%;
        };

        wrap.addEventListener('mousedown', (e) => {
            isDragging = true;
            updatePosition(e.clientX);
            pawAudio.playBloop(450);
        });

        window.addEventListener('mousemove', (e) => {
            if (!isDragging) return;
            updatePosition(e.clientX);
        });

        window.addEventListener('mouseup', () => {
            isDragging = false;
        });

        // Touch support
        wrap.addEventListener('touchstart', (e) => {
            isDragging = true;
            if (e.touches[0]) updatePosition(e.touches[0].clientX);
        }, { passive: true });

        window.addEventListener('touchmove', (e) => {
            if (!isDragging) return;
            if (e.touches[0]) updatePosition(e.touches[0].clientX);
        }, { passive: true });

        window.addEventListener('touchend', () => {
            isDragging = false;
        });
    });
}

// Stats counter animation
function initCounterAnimation() {
    const statElements = document.querySelectorAll('.stats-number');
    statElements.forEach(el => {
        const target = parseInt(el.innerText.replace(/[^0-9]/g, ''), 10);
        if (isNaN(target) || target === 0) return;

        let current = 0;
        const duration = 1200;
        const stepTime = 30;
        const step = Math.ceil(target / (duration / stepTime));

        const timer = setInterval(() => {
            current += step;
            if (current >= target) {
                current = target;
                clearInterval(timer);
            }
            el.innerText = current.toLocaleString();
        }, stepTime);
    });
}

// Global Confetti Celebration
function triggerConfetti() {
    if (typeof confetti === 'function') {
        confetti({
            particleCount: 100,
            spread: 70,
            origin: { y: 0.6 },
            colors: ['#FF5E62', '#6366F1', '#10B981', '#F59E0B', '#8B5CF6']
        });
    }
}
"""

pawbuddy_js_code = """/* ==========================================================================
   PawBuddy AI - Intelligent Assistant & Pet Matchmaker Studio
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
    // Floating PawBuddy Widget Toggle
    const bubbleBtn = document.getElementById('pawbuddy-bubble');
    const chatWindow = document.getElementById('pawbuddy-chat');
    const closeChatBtn = document.getElementById('close-pawbuddy-chat');

    if (bubbleBtn && chatWindow) {
        bubbleBtn.addEventListener('click', () => {
            chatWindow.classList.toggle('open');
            if (chatWindow.classList.contains('open')) {
                pawAudio.playBloop(700);
                const input = document.getElementById('pawbuddy-input');
                if (input) input.focus();
            }
        });
    }

    if (closeChatBtn && chatWindow) {
        closeChatBtn.addEventListener('click', () => {
            chatWindow.classList.remove('open');
            pawAudio.playBloop(400);
        });
    }

    // Quick Prompt Chips in Chat Window
    const promptChips = document.querySelectorAll('.prompt-chip');
    const chatInput = document.getElementById('pawbuddy-input');
    const chatForm = document.getElementById('pawbuddy-form');

    promptChips.forEach(chip => {
        chip.addEventListener('click', () => {
            if (chatInput) {
                chatInput.value = chip.getAttribute('data-prompt') || chip.innerText.trim();
                pawAudio.playBloop(600);
                if (chatForm) chatForm.dispatchEvent(new Event('submit'));
            }
        });
    });

    // Floating Chat Form Submission
    if (chatForm) {
        chatForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const message = chatInput.value.trim();
            if (!message) return;

            appendChatMessage('user', message);
            chatInput.value = '';
            pawAudio.playBloop(500);

            const typingId = appendChatTyping();

            try {
                const response = await fetch('/api/pawbuddy/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: message })
                });
                const data = await response.json();
                removeChatTyping(typingId);

                if (data && data.response) {
                    appendChatMessage('ai', data.response);
                    pawAudio.playPurr();
                } else {
                    appendChatMessage('ai', "I'm here to help with pet adoption, rescue advice, and care tips! Feel free to ask anything.");
                }
            } catch (err) {
                removeChatTyping(typingId);
                appendChatMessage('ai', "Woof! I had a little hiccup connecting to the server. Please try asking again!");
            }
        });
    }

    function appendChatMessage(sender, text) {
        const chatMessages = document.getElementById('pawbuddy-messages');
        if (!chatMessages) return;

        const bubble = document.createElement('div');
        bubble.className = sender === 'user' ? 'chat-bubble chat-bubble-user' : 'chat-bubble chat-bubble-ai';

        if (sender === 'ai') {
            bubble.innerHTML = <div class=\"d-flex align-items-center gap-1 mb-1 text-primary fw-bold small\"><i class=\"fas fa-robot\"></i> PawBuddy</div> + formatMarkdown(text);
        } else {
            bubble.innerText = text;
        }

        chatMessages.appendChild(bubble);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    let typingCounter = 0;
    function appendChatTyping() {
        const chatMessages = document.getElementById('pawbuddy-messages');
        if (!chatMessages) return null;
        typingCounter++;
        const typingId = 	yping-;
        const bubble = document.createElement('div');
        bubble.id = typingId;
        bubble.className = 'chat-bubble chat-bubble-ai text-muted small';
        bubble.innerHTML = '<i class=\"fas fa-circle-notch fa-spin text-primary me-1\"></i> PawBuddy is thinking...';
        chatMessages.appendChild(bubble);
        chatMessages.scrollTop = chatMessages.scrollHeight;
        return typingId;
    }

    function removeChatTyping(typingId) {
        if (!typingId) return;
        const el = document.getElementById(typingId);
        if (el) el.remove();
    }

    // Format simple bold and list text
    function formatMarkdown(text) {
        return text
            .replace(/\\*\\*(.*?)\\*\\*/g, '<strong></strong>')
            .replace(/\\n/g, '<br>')
            .replace(/• (.*?)(<br>|$)/g, '<li></li>');
    }

    // AI Compatibility Quiz in Studio
    const runMatchBtn = document.getElementById('btn-run-match');
    if (runMatchBtn) {
        runMatchBtn.addEventListener('click', async () => {
            const species = document.getElementById('pref-species')?.value || 'Any';
            const home = document.getElementById('pref-home')?.value || 'apartment';
            const activity = document.getElementById('pref-activity')?.value || 'moderate';
            const alone = document.getElementById('pref-alone')?.value || '4';
            const kids = document.getElementById('pref-kids')?.checked || false;
            const otherPets = document.getElementById('pref-other-pets')?.checked || false;

            const resultsContainer = document.getElementById('ai-results-container');
            const statusBadge = document.getElementById('match-status-badge');

            if (statusBadge) {
                statusBadge.className = 'badge bg-warning text-dark px-3 py-1 rounded-pill';
                statusBadge.innerText = 'Calculating AI Match...';
            }

            if (resultsContainer) {
                resultsContainer.innerHTML = 
                    <div class=\"col-12 text-center py-5\">
                        <div class=\"spinner-border text-primary mb-3\" role=\"status\"></div>
                        <h6 class=\"fw-bold\">Analyzing pet personality profiles...</h6>
                        <p class=\"text-muted small\">Matching space size, activity quotient, and temperament</p>
                    </div>
                ;
            }

            pawAudio.playBloop(650);

            try {
                const res = await fetch('/api/pawbuddy/recommend', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        species, home_type: home, activity_level: activity,
                        alone_hours: alone, has_kids: kids, has_other_pets: otherPets
                    })
                });

                const data = await res.json();
                if (statusBadge) {
                    statusBadge.className = 'badge bg-success px-3 py-1 rounded-pill';
                    statusBadge.innerText = 'Top AI Matches';
                }

                renderAiResults(data.recommendations || []);
                triggerConfetti();
                pawAudio.playCelebrationChime();
            } catch (e) {
                if (resultsContainer) {
                    resultsContainer.innerHTML = '<div class=\"col-12 text-center text-danger py-4\">Could not load recommendations. Please try again.</div>';
                }
            }
        });
    }

    function renderAiResults(pets) {
        const resultsContainer = document.getElementById('ai-results-container');
        if (!resultsContainer) return;

        if (!pets || pets.length === 0) {
            resultsContainer.innerHTML = 
                <div class=\"col-12 text-center py-5 text-muted\">
                    <i class=\"fas fa-paw fs-1 mb-2 text-warning\"></i>
                    <h6>No direct matches found for strict criteria.</h6>
                    <p class=\"small\">Try broadening your living space or species preferences!</p>
                </div>
            ;
            return;
        }

        let html = '';
        pets.forEach((p, idx) => {
            const score = p.compatibility_score || (95 - idx * 6);
            html += 
                <div class=\"col-md-6\">
                    <div class=\"card card-custom h-100 p-3 border-top border-4 border-primary\">
                        <div class=\"d-flex gap-3 align-items-center mb-3\">
                            <img src=\"\" alt=\"\" style=\"width: 68px; height: 68px; border-radius: 18px; object-fit: cover;\">
                            <div>
                                <h6 class=\"fw-bold mb-0 text-dark\"></h6>
                                <small class=\"text-muted\"> • </small>
                                <div class=\"mt-1\">
                                    <span class=\"badge bg-success-subtle text-success fw-bold small\">
                                        <i class=\"fas fa-heart me-1\"></i> % AI Match
                                    </span>
                                </div>
                            </div>
                        </div>
                        <p class=\"small text-muted mb-3\"></p>
                        <div class=\"mt-auto d-flex gap-2\">
                            <a href=\"/pets/\" class=\"btn btn-primary btn-sm rounded-pill flex-grow-1 fw-bold\">View Profile</a>
                            <a href=\"/adoption/apply/\" class=\"btn btn-outline-success btn-sm rounded-pill px-3\">Adopt</a>
                        </div>
                    </div>
                </div>
            ;
        });

        resultsContainer.innerHTML = html;
    }
});
"""

with open('static/js/main.js', 'w', encoding='utf-8') as f:
    f.write(main_js_code)

with open('static/js/pawbuddy.js', 'w', encoding='utf-8') as f:
    f.write(pawbuddy_js_code)

print('Updated static/js/main.js and static/js/pawbuddy.js successfully!')
