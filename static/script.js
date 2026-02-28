"use strict";
/* ═══════════════════════════════════════════
   STYLE SENSE — Frontend Logic (TypeScript)
   ═══════════════════════════════════════════ */
// ─────────────────────────────────────────────
// State
// ─────────────────────────────────────────────
const quizAnswers = {};
let currentQuizStep = 1;
const totalQuizSteps = 5;
// ─────────────────────────────────────────────
// DOM Helpers
// ─────────────────────────────────────────────
function $(selector) {
    return document.querySelector(selector);
}
function $$(selector) {
    return document.querySelectorAll(selector);
}
// ─────────────────────────────────────────────
// Navigation
// ─────────────────────────────────────────────
function initNavigation() {
    const navbar = $('#navbar');
    const navToggle = $('#navToggle');
    const navLinks = $('.nav-links');
    // Scroll effect
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        }
        else {
            navbar.classList.remove('scrolled');
        }
    });
    // Mobile toggle
    navToggle?.addEventListener('click', () => {
        navLinks.classList.toggle('open');
    });
    // Close mobile menu on link click
    $$('.nav-link').forEach((link) => {
        link.addEventListener('click', () => {
            navLinks.classList.remove('open');
        });
    });
}
// ─────────────────────────────────────────────
// Hero Counter Animation
// ─────────────────────────────────────────────
function animateCounters() {
    $$('.stat-number').forEach((el) => {
        const target = parseInt(el.getAttribute('data-count') || '0', 10);
        const duration = 2000;
        const startTime = performance.now();
        function updateCount(currentTime) {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            const easeOut = 1 - Math.pow(1 - progress, 3);
            const current = Math.round(target * easeOut);
            el.textContent = current.toString();
            if (progress < 1) {
                requestAnimationFrame(updateCount);
            }
        }
        requestAnimationFrame(updateCount);
    });
}
// ─────────────────────────────────────────────
// Style Quiz
// ─────────────────────────────────────────────
function initQuiz() {
    $$('.quiz-option').forEach((option) => {
        option.addEventListener('click', () => {
            const question = option.getAttribute('data-question') || '';
            const answer = option.getAttribute('data-answer') || '';
            quizAnswers[question] = answer;
            // Highlight selected option briefly
            const siblings = option.parentElement.querySelectorAll('.quiz-option');
            siblings.forEach((sib) => sib.style.opacity = '0.5');
            option.style.opacity = '1';
            option.style.borderColor = 'var(--accent-1)';
            // Move to next step after a short delay
            setTimeout(() => {
                if (currentQuizStep < totalQuizSteps) {
                    currentQuizStep++;
                    showQuizStep(currentQuizStep);
                }
                else {
                    submitQuiz();
                }
            }, 400);
        });
    });
}
function showQuizStep(step) {
    $$('.quiz-step').forEach((el) => {
        el.classList.remove('active');
    });
    const target = document.querySelector(`.quiz-step[data-step="${step}"]`);
    if (target) {
        target.classList.add('active');
    }
}
async function submitQuiz() {
    const quizContainer = $('#quizContainer');
    const quizResult = $('#quizResult');
    try {
        const response = await fetch('/api/style-quiz', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ answers: quizAnswers }),
        });
        const data = await response.json();
        if (data.success) {
            renderQuizResult(data);
            quizContainer.classList.add('hidden');
            quizResult.classList.remove('hidden');
        }
    }
    catch (error) {
        console.error('Quiz submission failed:', error);
    }
}
function renderQuizResult(data) {
    const resultIcon = $('#resultIcon');
    const resultTitle = $('#resultTitle');
    const resultDesc = $('#resultDesc');
    const confidenceFill = $('#confidenceFill');
    const confidenceValue = $('#confidenceValue');
    const resultTips = $('#resultTips');
    resultIcon.textContent = data.profile.icon;
    resultTitle.textContent = data.profile.name;
    resultDesc.textContent = data.profile.description;
    confidenceValue.textContent = `${data.confidence}%`;
    // Animate confidence bar
    setTimeout(() => {
        confidenceFill.style.width = `${data.confidence}%`;
    }, 100);
    // Render tips
    resultTips.innerHTML = `
        <h4>Style Tips for You</h4>
        <ul>
            ${data.profile.tips.map((tip) => `<li>${tip}</li>`).join('')}
        </ul>
    `;
}
function resetQuiz() {
    const quizContainer = $('#quizContainer');
    const quizResult = $('#quizResult');
    // Reset state
    Object.keys(quizAnswers).forEach((key) => delete quizAnswers[key]);
    currentQuizStep = 1;
    // Reset UI
    $$('.quiz-option').forEach((opt) => {
        opt.style.opacity = '1';
        opt.style.borderColor = '';
    });
    showQuizStep(1);
    quizResult.classList.add('hidden');
    quizContainer.classList.remove('hidden');
}
// ─────────────────────────────────────────────
// Recommendations
// ─────────────────────────────────────────────
function initPills() {
    $$('.pill-group').forEach((group) => {
        const pills = group.querySelectorAll('.pill');
        pills.forEach((pill) => {
            pill.addEventListener('click', () => {
                pills.forEach((p) => p.classList.remove('active'));
                pill.classList.add('active');
            });
        });
    });
}
function getSelectedValue(groupId) {
    const group = document.getElementById(groupId);
    if (!group)
        return '';
    const active = group.querySelector('.pill.active');
    return active?.getAttribute('data-value') || '';
}
async function getRecommendations() {
    const occasion = getSelectedValue('occasionPills');
    const style = getSelectedValue('stylePills');
    const season = getSelectedValue('seasonPills');
    const btnLoader = $('#btnLoader');
    const generateBtn = $('#generateBtn');
    // Show loader
    btnLoader.classList.remove('hidden');
    generateBtn.disabled = true;
    try {
        const response = await fetch('/api/recommend', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ occasion, style, season }),
        });
        const data = await response.json();
        if (data.success) {
            renderRecommendations(data);
        }
    }
    catch (error) {
        console.error('Recommendation fetch failed:', error);
    }
    finally {
        btnLoader.classList.add('hidden');
        generateBtn.disabled = false;
    }
}
function renderRecommendations(data) {
    const grid = $('#recommendGrid');
    const aiNote = $('#aiNote');
    // Show AI note
    aiNote.textContent = data.ai_note;
    aiNote.classList.remove('hidden');
    // Render cards with staggered animation
    grid.innerHTML = data.recommendations.map((rec, index) => `
        <div class="rec-card" style="animation-delay: ${index * 0.1}s">
            <div class="rec-card-header">
                <span class="rec-category">${rec.category}</span>
                <span class="rec-emoji">${rec.emoji}</span>
            </div>
            <h4 class="rec-name">${rec.item}</h4>
            <p class="rec-reason">${rec.reason}</p>
            <div class="rec-colors">
                ${rec.colors.map((color) => `<span class="rec-color-tag">${color}</span>`).join('')}
            </div>
            <div class="rec-footer">
                <span class="rec-price">$${rec.price}</span>
                <div class="rec-score">
                    <span>${rec.match_score}%</span>
                    <div class="score-bar">
                        <div class="score-fill" style="width: ${rec.match_score}%"></div>
                    </div>
                </div>
            </div>
        </div>
    `).join('');
}
// ─────────────────────────────────────────────
// Trending
// ─────────────────────────────────────────────
async function loadTrending() {
    try {
        const response = await fetch('/api/trending');
        const data = await response.json();
        if (data.success) {
            renderTrending(data.trends);
        }
    }
    catch (error) {
        console.error('Trending fetch failed:', error);
    }
}
function renderTrending(trends) {
    const grid = $('#trendingGrid');
    grid.innerHTML = trends.map((trend, index) => `
        <div class="trend-card reveal" style="transition-delay: ${index * 0.08}s">
            <div class="trend-header">
                <div class="trend-emoji">${trend.emoji}</div>
                <div class="trend-score-badge">${trend.trend_score}</div>
            </div>
            <h4 class="trend-title">${trend.title}</h4>
            <p class="trend-desc">${trend.desc}</p>
            <div class="trend-tags">
                ${trend.tags.map((tag) => `<span class="trend-tag">${tag}</span>`).join('')}
            </div>
        </div>
    `).join('');
    // Trigger scroll reveal
    observeElements();
}
// ─────────────────────────────────────────────
// Color Lab
// ─────────────────────────────────────────────
function initColorLab() {
    $$('.palette-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
            $$('.palette-btn').forEach((b) => b.classList.remove('active'));
            btn.classList.add('active');
            const paletteType = btn.getAttribute('data-type') || 'warm';
            loadPalette(paletteType);
        });
    });
    // Load default palette
    loadPalette('warm');
}
async function loadPalette(type) {
    try {
        const response = await fetch('/api/color-palette', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ type }),
        });
        const data = await response.json();
        if (data.success) {
            renderPalette(data.colors, data.description);
        }
    }
    catch (error) {
        console.error('Palette fetch failed:', error);
    }
}
async function generateCustomPalette() {
    const colorInput = $('#customColor');
    const color = colorInput.value;
    // Deactivate presets
    $$('.palette-btn').forEach((b) => b.classList.remove('active'));
    try {
        const response = await fetch('/api/color-palette', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ color }),
        });
        const data = await response.json();
        if (data.success) {
            renderPalette(data.colors, data.description);
        }
    }
    catch (error) {
        console.error('Custom palette generation failed:', error);
    }
}
function renderPalette(colors, description) {
    const display = $('#paletteDisplay');
    const descEl = $('#paletteDescription');
    display.innerHTML = colors.map((color) => `
        <div class="palette-swatch" 
             style="background: ${color}" 
             onclick="copySwatch(this, '${color}')"
             title="Click to copy">
            <span>${color}</span>
            <span class="copied-msg">Copied!</span>
        </div>
    `).join('');
    descEl.textContent = description;
}
function copySwatch(el, color) {
    navigator.clipboard.writeText(color).then(() => {
        el.classList.add('copied');
        setTimeout(() => el.classList.remove('copied'), 1000);
    });
}
// ─────────────────────────────────────────────
// Scroll Reveal (Intersection Observer)
// ─────────────────────────────────────────────
function observeElements() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, { threshold: 0.1 });
    $$('.reveal').forEach((el) => observer.observe(el));
}
// ─────────────────────────────────────────────
// Initialize App
// ─────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    animateCounters();
    initQuiz();
    initPills();
    initColorLab();
    loadTrending();
    observeElements();
});
// Expose functions to global scope for inline HTML handlers
window.getRecommendations = getRecommendations;
window.generateCustomPalette = generateCustomPalette;
window.resetQuiz = resetQuiz;
window.copySwatch = copySwatch;
