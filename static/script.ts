/* ═══════════════════════════════════════════
   STYLE SENSE — Frontend Logic (TypeScript)
   ═══════════════════════════════════════════ */

// ─────────────────────────────────────────────
// Type Definitions
// ─────────────────────────────────────────────

interface Recommendation {
    category: string;
    item: string;
    colors: string[];
    price: number;
    emoji: string;
    match_score: number;
    reason: string;
}

interface RecommendResponse {
    success: boolean;
    occasion: string;
    style: string;
    season: string;
    recommendations: Recommendation[];
    ai_note: string;
}

interface TrendItem {
    title: string;
    desc: string;
    tags: string[];
    emoji: string;
    trend_score: number;
}

interface TrendResponse {
    success: boolean;
    trends: TrendItem[];
}

interface PaletteResponse {
    success: boolean;
    name: string;
    colors: string[];
    description: string;
}

interface StyleProfile {
    name: string;
    description: string;
    icon: string;
    color: string;
    tips: string[];
}

interface QuizResponse {
    success: boolean;
    style_key: string;
    profile: StyleProfile;
    scores: Record<string, number>;
    confidence: number;
}

// ─────────────────────────────────────────────
// State
// ─────────────────────────────────────────────

const quizAnswers: Record<string, string> = {};
let currentQuizStep: number = 1;
const totalQuizSteps: number = 5;

// ─────────────────────────────────────────────
// DOM Helpers
// ─────────────────────────────────────────────

function $(selector: string): HTMLElement | null {
    return document.querySelector(selector);
}

function $$(selector: string): NodeListOf<HTMLElement> {
    return document.querySelectorAll(selector);
}

// ─────────────────────────────────────────────
// Navigation
// ─────────────────────────────────────────────

function initNavigation(): void {
    const navbar = $('#navbar') as HTMLElement;
    const navToggle = $('#navToggle') as HTMLElement;
    const navLinks = $('.nav-links') as HTMLElement;

    // Scroll effect
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });

    // Mobile toggle
    navToggle?.addEventListener('click', () => {
        navLinks.classList.toggle('open');
    });

    // Close mobile menu on link click
    $$('.nav-link').forEach((link: HTMLElement) => {
        link.addEventListener('click', () => {
            navLinks.classList.remove('open');
        });
    });
}

// ─────────────────────────────────────────────
// Hero Counter Animation
// ─────────────────────────────────────────────

function animateCounters(): void {
    $$('.stat-number').forEach((el: HTMLElement) => {
        const target: number = parseInt(el.getAttribute('data-count') || '0', 10);
        const duration: number = 2000;
        const startTime: number = performance.now();

        function updateCount(currentTime: number): void {
            const elapsed: number = currentTime - startTime;
            const progress: number = Math.min(elapsed / duration, 1);
            const easeOut: number = 1 - Math.pow(1 - progress, 3);
            const current: number = Math.round(target * easeOut);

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

function initQuiz(): void {
    $$('.quiz-option').forEach((option: HTMLElement) => {
        option.addEventListener('click', () => {
            const question: string = option.getAttribute('data-question') || '';
            const answer: string = option.getAttribute('data-answer') || '';

            quizAnswers[question] = answer;

            // Highlight selected option briefly
            const siblings: NodeListOf<HTMLElement> = option.parentElement!.querySelectorAll('.quiz-option');
            siblings.forEach((sib: HTMLElement) => sib.style.opacity = '0.5');
            option.style.opacity = '1';
            option.style.borderColor = 'var(--accent-1)';

            // Move to next step after a short delay
            setTimeout(() => {
                if (currentQuizStep < totalQuizSteps) {
                    currentQuizStep++;
                    showQuizStep(currentQuizStep);
                } else {
                    submitQuiz();
                }
            }, 400);
        });
    });
}

function showQuizStep(step: number): void {
    $$('.quiz-step').forEach((el: HTMLElement) => {
        el.classList.remove('active');
    });

    const target: HTMLElement | null = document.querySelector(`.quiz-step[data-step="${step}"]`);
    if (target) {
        target.classList.add('active');
    }
}

async function submitQuiz(): Promise<void> {
    const quizContainer = $('#quizContainer') as HTMLElement;
    const quizResult = $('#quizResult') as HTMLElement;

    try {
        const response: Response = await fetch('/api/style-quiz', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ answers: quizAnswers }),
        });

        const data: QuizResponse = await response.json();

        if (data.success) {
            renderQuizResult(data);
            quizContainer.classList.add('hidden');
            quizResult.classList.remove('hidden');
        }
    } catch (error) {
        console.error('Quiz submission failed:', error);
    }
}

function renderQuizResult(data: QuizResponse): void {
    const resultIcon = $('#resultIcon') as HTMLElement;
    const resultTitle = $('#resultTitle') as HTMLElement;
    const resultDesc = $('#resultDesc') as HTMLElement;
    const confidenceFill = $('#confidenceFill') as HTMLElement;
    const confidenceValue = $('#confidenceValue') as HTMLElement;
    const resultTips = $('#resultTips') as HTMLElement;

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
            ${data.profile.tips.map((tip: string) => `<li>${tip}</li>`).join('')}
        </ul>
    `;
}

function resetQuiz(): void {
    const quizContainer = $('#quizContainer') as HTMLElement;
    const quizResult = $('#quizResult') as HTMLElement;

    // Reset state
    Object.keys(quizAnswers).forEach((key: string) => delete quizAnswers[key]);
    currentQuizStep = 1;

    // Reset UI
    $$('.quiz-option').forEach((opt: HTMLElement) => {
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

function initPills(): void {
    $$('.pill-group').forEach((group: HTMLElement) => {
        const pills: NodeListOf<HTMLElement> = group.querySelectorAll('.pill');
        pills.forEach((pill: HTMLElement) => {
            pill.addEventListener('click', () => {
                pills.forEach((p: HTMLElement) => p.classList.remove('active'));
                pill.classList.add('active');
            });
        });
    });
}

function getSelectedValue(groupId: string): string {
    const group = document.getElementById(groupId);
    if (!group) return '';
    const active: HTMLElement | null = group.querySelector('.pill.active');
    return active?.getAttribute('data-value') || '';
}

async function getRecommendations(): Promise<void> {
    const occasion: string = getSelectedValue('occasionPills');
    const style: string = getSelectedValue('stylePills');
    const season: string = getSelectedValue('seasonPills');

    const btnLoader = $('#btnLoader') as HTMLElement;
    const generateBtn = $('#generateBtn') as HTMLButtonElement;

    // Show loader
    btnLoader.classList.remove('hidden');
    generateBtn.disabled = true;

    try {
        const response: Response = await fetch('/api/recommend', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ occasion, style, season }),
        });

        const data: RecommendResponse = await response.json();

        if (data.success) {
            renderRecommendations(data);
        }
    } catch (error) {
        console.error('Recommendation fetch failed:', error);
    } finally {
        btnLoader.classList.add('hidden');
        generateBtn.disabled = false;
    }
}

function renderRecommendations(data: RecommendResponse): void {
    const grid = $('#recommendGrid') as HTMLElement;
    const aiNote = $('#aiNote') as HTMLElement;

    // Show AI note
    aiNote.textContent = data.ai_note;
    aiNote.classList.remove('hidden');

    // Render cards with staggered animation
    grid.innerHTML = data.recommendations.map((rec: Recommendation, index: number) => `
        <div class="rec-card" style="animation-delay: ${index * 0.1}s">
            <div class="rec-card-header">
                <span class="rec-category">${rec.category}</span>
                <span class="rec-emoji">${rec.emoji}</span>
            </div>
            <h4 class="rec-name">${rec.item}</h4>
            <p class="rec-reason">${rec.reason}</p>
            <div class="rec-colors">
                ${rec.colors.map((color: string) => `<span class="rec-color-tag">${color}</span>`).join('')}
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

async function loadTrending(): Promise<void> {
    try {
        const response: Response = await fetch('/api/trending');
        const data: TrendResponse = await response.json();

        if (data.success) {
            renderTrending(data.trends);
        }
    } catch (error) {
        console.error('Trending fetch failed:', error);
    }
}

function renderTrending(trends: TrendItem[]): void {
    const grid = $('#trendingGrid') as HTMLElement;

    grid.innerHTML = trends.map((trend: TrendItem, index: number) => `
        <div class="trend-card reveal" style="transition-delay: ${index * 0.08}s">
            <div class="trend-header">
                <div class="trend-emoji">${trend.emoji}</div>
                <div class="trend-score-badge">${trend.trend_score}</div>
            </div>
            <h4 class="trend-title">${trend.title}</h4>
            <p class="trend-desc">${trend.desc}</p>
            <div class="trend-tags">
                ${trend.tags.map((tag: string) => `<span class="trend-tag">${tag}</span>`).join('')}
            </div>
        </div>
    `).join('');

    // Trigger scroll reveal
    observeElements();
}

// ─────────────────────────────────────────────
// Color Lab
// ─────────────────────────────────────────────

function initColorLab(): void {
    $$('.palette-btn').forEach((btn: HTMLElement) => {
        btn.addEventListener('click', () => {
            $$('.palette-btn').forEach((b: HTMLElement) => b.classList.remove('active'));
            btn.classList.add('active');
            const paletteType: string = btn.getAttribute('data-type') || 'warm';
            loadPalette(paletteType);
        });
    });

    // Load default palette
    loadPalette('warm');
}

async function loadPalette(type: string): Promise<void> {
    try {
        const response: Response = await fetch('/api/color-palette', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ type }),
        });

        const data: PaletteResponse = await response.json();

        if (data.success) {
            renderPalette(data.colors, data.description);
        }
    } catch (error) {
        console.error('Palette fetch failed:', error);
    }
}

async function generateCustomPalette(): Promise<void> {
    const colorInput = $('#customColor') as HTMLInputElement;
    const color: string = colorInput.value;

    // Deactivate presets
    $$('.palette-btn').forEach((b: HTMLElement) => b.classList.remove('active'));

    try {
        const response: Response = await fetch('/api/color-palette', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ color }),
        });

        const data: PaletteResponse = await response.json();

        if (data.success) {
            renderPalette(data.colors, data.description);
        }
    } catch (error) {
        console.error('Custom palette generation failed:', error);
    }
}

function renderPalette(colors: string[], description: string): void {
    const display = $('#paletteDisplay') as HTMLElement;
    const descEl = $('#paletteDescription') as HTMLElement;

    display.innerHTML = colors.map((color: string) => `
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

function copySwatch(el: HTMLElement, color: string): void {
    navigator.clipboard.writeText(color).then(() => {
        el.classList.add('copied');
        setTimeout(() => el.classList.remove('copied'), 1000);
    });
}

// ─────────────────────────────────────────────
// Scroll Reveal (Intersection Observer)
// ─────────────────────────────────────────────

function observeElements(): void {
    const observer: IntersectionObserver = new IntersectionObserver(
        (entries: IntersectionObserverEntry[]) => {
            entries.forEach((entry: IntersectionObserverEntry) => {
                if (entry.isIntersecting) {
                    (entry.target as HTMLElement).classList.add('visible');
                }
            });
        },
        { threshold: 0.1 }
    );

    $$('.reveal').forEach((el: HTMLElement) => observer.observe(el));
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
(window as any).getRecommendations = getRecommendations;
(window as any).generateCustomPalette = generateCustomPalette;
(window as any).resetQuiz = resetQuiz;
(window as any).copySwatch = copySwatch;
