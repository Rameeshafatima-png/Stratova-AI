
const $ = id => document.getElementById(id);

let strategyId = null;
let reportData = null;

const names = [
    'Idea Validation',
    'Market Research',
    'Competitor Analysis',
    'Business Model',
    'Financial Planning',
    'Investor Pitch'
];

// ======================================================
// SAFE HTML
// ======================================================

function esc(value) {
    return String(value ?? '').replace(/[&<>"']/g, char => ({
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;'
    }[char]));
}

// ======================================================
// MARKDOWN CLEANER
// ======================================================

function cleanMarkdown(value) {
    let text = String(value ?? '');

    // Remove escaped Markdown symbols
    text = text.replace(/\\([\\`*_{}\[\]()#+\-.!|>])/g, '$1');

    // Convert escaped HTML line breaks
    text = text.replace(/\\?\s*<br\s*\/?>/gi, '\n');

    // Remove excessive empty lines
    text = text.replace(/\n{3,}/g, '\n\n');

    return text.trim();
}

// ======================================================
// INLINE MARKDOWN
// ======================================================

function inlineMarkdown(value) {
    let text = esc(value);

    // Inline code
    text = text.replace(/`([^`]+)`/g, '<code>$1</code>');

    // Bold
    text = text.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    text = text.replace(/__(.+?)__/g, '<strong>$1</strong>');

    // Italic
    text = text.replace(/\*(.+?)\*/g, '<em>$1</em>');
    text = text.replace(/_(.+?)_/g, '<em>$1</em>');

    return text;
}

// ======================================================
// MARKDOWN TABLE
// ======================================================

function renderTable(rows) {
    if (!rows.length) return '';

    const cells = row => row
        .split('|')
        .map(cell => cell.trim())
        .filter((cell, index, arr) => {
            if (index === 0 && cell === '') return false;
            if (index === arr.length - 1 && cell === '') return false;
            return true;
        });

    const headers = cells(rows[0]);

    let bodyRows = rows.slice(1);

    // Remove Markdown separator row
    if (bodyRows.length && /^\s*\|?\s*:?-{2,}/.test(bodyRows[0])) {
        bodyRows.shift();
    }

    return `
        <div class="markdown-table-wrap">
            <table class="markdown-table">
                <thead>
                    <tr>
                        ${headers.map(h => `<th>${inlineMarkdown(h)}</th>`).join('')}
                    </tr>
                </thead>
                <tbody>
                    ${bodyRows.map(row => `
                        <tr>
                            ${cells(row).map(cell => `<td>${inlineMarkdown(cell)}</td>`).join('')}
                        </tr>
                    `).join('')}
                </tbody>
            </table>
        </div>
    `;
}

// ======================================================
// MARKDOWN RENDERER
// ======================================================

function markdownToHTML(input) {
    const text = cleanMarkdown(input);

    if (!text) {
        return '<p class="empty-content">No content available.</p>';
    }

    const lines = text.split('\n');

    let html = '';
    let paragraph = [];
    let listItems = [];
    let listType = null;
    let tableRows = [];

    function flushParagraph() {
        if (paragraph.length) {
            html += `<p>${paragraph.map(inlineMarkdown).join(' ')}</p>`;
            paragraph = [];
        }
    }

    function flushList() {
        if (!listItems.length) return;

        const tag = listType === 'ordered' ? 'ol' : 'ul';

        html += `<${tag} class="markdown-list">
            ${listItems.map(item => `<li>${inlineMarkdown(item)}</li>`).join('')}
        </${tag}>`;

        listItems = [];
        listType = null;
    }

    function flushTable() {
        if (!tableRows.length) return;

        html += renderTable(tableRows);
        tableRows = [];
    }

    function flushAll() {
        flushParagraph();
        flushList();
        flushTable();
    }

    for (let i = 0; i < lines.length; i++) {
        const line = lines[i].trim();

        // Empty line
        if (!line) {
            flushAll();
            continue;
        }

        // Markdown table
        if (line.includes('|') && line.split('|').length >= 3) {
            flushParagraph();
            flushList();
            tableRows.push(line);
            continue;
        } else {
            flushTable();
        }

        // Heading
        const heading = line.match(/^(#{1,4})\s+(.+)$/);

        if (heading) {
            flushAll();

            const level = Math.min(heading[1].length + 1, 5);

            html += `<h${level}>${inlineMarkdown(heading[2])}</h${level}>`;
            continue;
        }

        // Horizontal line
        if (/^(-{3,}|\*{3,}|_{3,})$/.test(line)) {
            flushAll();
            html += '<hr>';
            continue;
        }

        // Bullet list
        const bullet = line.match(/^[-*+]\s+(.+)$/);

        if (bullet) {
            flushParagraph();

            if (listType && listType !== 'unordered') {
                flushList();
            }

            listType = 'unordered';
            listItems.push(bullet[1]);
            continue;
        }

        // Numbered list
        const numbered = line.match(/^\d+[.)]\s+(.+)$/);

        if (numbered) {
            flushParagraph();

            if (listType && listType !== 'ordered') {
                flushList();
            }

            listType = 'ordered';
            listItems.push(numbered[1]);
            continue;
        }

        // Block quote
        if (line.startsWith('>')) {
            flushAll();
            html += `<blockquote>${inlineMarkdown(line.replace(/^>\s*/, ''))}</blockquote>`;
            continue;
        }

        // Normal paragraph
        flushList();
        paragraph.push(line);
    }

    flushAll();

    return `<div class="markdown-content">${html}</div>`;
}

// ======================================================
// TOAST
// ======================================================

function toast(message) {
    const element = $('toast');

    if (!element) return;

    element.textContent = message;
    element.classList.add('show');

    setTimeout(() => element.classList.remove('show'), 2600);
}

// ======================================================
// API
// ======================================================

async function api(url, options = {}) {
    const response = await fetch(url, {
        headers: {
            'Content-Type': 'application/json',
            ...(options.headers || {})
        },
        ...options
    });

    let data = {};

    try {
        data = await response.json();
    } catch {
        // Response may not contain JSON
    }

    if (!response.ok) {
        throw new Error(data.detail || 'Request failed');
    }

    return data;
}

// ======================================================
// NAVIGATION
// ======================================================

function newView() {
    ['history', 'progress', 'report'].forEach(id => {
        $(id)?.classList.add('hidden');
    });

    $('form-panel')?.classList.remove('hidden');
    $('hero')?.classList.remove('hidden');

    $('crumb').textContent = 'New strategy';

    $('new-nav')?.classList.add('active');
    $('history-nav')?.classList.remove('active');

    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

function historyView() {
    ['hero', 'form-panel', 'progress', 'report'].forEach(id => {
        $(id)?.classList.add('hidden');
    });

    $('history')?.classList.remove('hidden');

    $('crumb').textContent = 'Strategy history';

    $('history-nav')?.classList.add('active');
    $('new-nav')?.classList.remove('active');

    loadHistory();
}

$('new-nav').onclick = newView;
$('history-nav').onclick = historyView;
$('refresh').onclick = loadHistory;

// ======================================================
// STRATOVA SMART EXAMPLE LOADER - FIXED
// ======================================================

document.querySelectorAll('[data-example]').forEach(button => {

    button.addEventListener('click', function () {

        const fields = [
            ['idea', 'example'],
            ['industry', 'industry'],
            ['target', 'target'],
            ['location', 'location'],
            ['budget', 'budget'],
            ['context', 'context']
        ];

        fields.forEach(([fieldId, attribute]) => {

            const field = document.getElementById(fieldId);

            if (!field) {
                console.error('Field missing:', fieldId);
                return;
            }

            field.value = this.dataset[attribute] || '';

            field.dispatchEvent(new Event('input', {
                bubbles: true
            }));

            field.dispatchEvent(new Event('change', {
                bubbles: true
            }));

        });

        console.log('Example loaded:', this.dataset);

        toast('All startup fields filled successfully!');

    });

});
// ======================================================
// AGENT PROGRESS
// ======================================================

function progressDraw() {
    $('progress-list').innerHTML = names.map((name, index) => `
        <div id="p${index}">
            ${esc(name)}
            <span>○</span>
        </div>
    `).join('');

    names.forEach((name, index) => {
        setTimeout(() => {
            const element = $('p' + index);

            if (element) {
                element.classList.add('active');
                element.querySelector('span').textContent = '◌';
            }
        }, index * 500);
    });
}

// ======================================================
// ANALYZE FORM
// ======================================================

$('form').addEventListener('submit', async event => {
    event.preventDefault();

    const idea = $('idea').value.trim();

    if (idea.length < 10) {
        toast('Describe your startup idea in at least 10 characters.');
        return;
    }

    $('generate').disabled = true;

    $('progress').classList.remove('hidden');
    $('report').classList.add('hidden');

    progressDraw();

    $('progress').scrollIntoView({
        behavior: 'smooth'
    });

    try {
        const data = await api('/api/analyze', {
            method: 'POST',
            body: JSON.stringify({
                idea,
                industry: $('industry').value,
                target_market: $('target').value,
                location: $('location').value,
                budget: $('budget').value,
                founder_context: $('context').value
            })
        });

        strategyId = data.id;
        reportData = data.report;

        names.forEach((name, index) => {
            const element = $('p' + index);

            if (element) {
                element.className = 'done';
                element.querySelector('span').textContent = '✓';
            }
        });

        render(data.report);

        $('report').classList.remove('hidden');

        $('report').scrollIntoView({
            behavior: 'smooth'
        });

        toast('Strategy generated successfully. Review it before approval.');

    } catch (error) {
        toast(error.message);
        $('progress').classList.add('hidden');

    } finally {
        $('generate').disabled = false;
    }
});

// ======================================================
// REPORT RENDERER
// ======================================================

function render(data) {
    if (!data) return;

    $('report-title').textContent =
        (data.industry || 'Startup') + ' Strategy Blueprint';

    $('meta').textContent =
        'Created ' +
        new Date(data.created_at || Date.now()).toLocaleString() +
        ' · ' +
        (data.status || 'draft');

    // AI agent outputs with Markdown rendering
    const sections = [
        'validation',
        'market_research',
        'competitor_analysis',
        'business_model',
        'financial_plan',
        'investor_pitch'
    ];

    sections.forEach(key => {
        const element = $(key);

        if (!element) return;

        element.innerHTML = markdownToHTML(
            data[key] || 'Section unavailable.'
        );
    });

    // SWOT
    const swot = data.swot || {};

    $('swot').innerHTML = Object.entries(swot).map(([key, values]) => `
        <div class="swot-card">
            <h4>${esc(key)}</h4>
            <ul>
                ${(values || []).map(value => `
                    <li>${esc(value)}</li>
                `).join('')}
            </ul>
        </div>
    `).join('');

    // Business Model Canvas
    const canvas = data.business_model_canvas || {};

    $('canvas').innerHTML = Object.entries(canvas).map(([key, value]) => `
        <div class="canvas-card">
            <h4>${esc(key)}</h4>
            <p>${esc(value)}</p>
        </div>
    `).join('');

    // Approval
    const approved = data.status === 'approved';

    $('status').textContent = approved
        ? 'Approved'
        : 'Pending review';

    $('status').classList.toggle('approved', approved);

    $('approve').disabled = approved;

    $('approve').textContent = approved
        ? 'Approved ✓'
        : 'Approve & finalize ✓';

    $('pdf').classList.toggle('disabled', !approved);
}

// ======================================================
// APPROVAL
// ======================================================

$('approve').onclick = async () => {
    try {
        const data = await api(
            `/api/strategies/${strategyId}/approve`,
            {
                method: 'POST',
                body: JSON.stringify({
                    approved: true
                })
            }
        );

        reportData = data.report;

        render(data.report);

        toast('Strategy approved. PDF export unlocked.');

    } catch (error) {
        toast(error.message);
    }
};

// ======================================================
// PDF
// ======================================================

$('pdf').onclick = () => {
    if (
        strategyId &&
        !$('pdf').classList.contains('disabled')
    ) {
        window.open(
            `/api/strategies/${strategyId}/pdf`,
            '_blank'
        );
    }
};

// ======================================================
// HISTORY
// ======================================================

async function loadHistory() {
    const box = $('history-list');

    box.innerHTML = '<div class="empty">Loading strategies...</div>';

    try {
        const data = await api('/api/strategies');

        if (!data.items || !data.items.length) {
            box.innerHTML = `
                <div class="empty">
                    No saved strategies yet. Create your first analysis.
                </div>
            `;
            return;
        }

        box.innerHTML = data.items.map(item => `
            <div class="history-card">
                <div>
                    <h4>
                        ${esc(item.idea.slice(0, 115))}
                        ${item.idea.length > 115 ? '…' : ''}
                    </h4>

                    <p>
                        ${esc(item.industry || 'Industry unspecified')}
                        · ${new Date(item.created_at).toLocaleString()}
                        · ${esc(item.status)}
                    </p>
                </div>

                <button class="outline" data-id="${esc(item.id)}">
                    Open report ↗
                </button>
            </div>
        `).join('');

        box.querySelectorAll('[data-id]').forEach(button => {
            button.onclick = () => openSaved(button.dataset.id);
        });

    } catch (error) {
        box.innerHTML = `
            <div class="empty">${esc(error.message)}</div>
        `;
    }
}

// ======================================================
// OPEN SAVED STRATEGY
// ======================================================

async function openSaved(id) {
    try {
        const data = await api('/api/strategies/' + id);

        strategyId = id;
        reportData = data.data;

        render(data.data);

        $('history').classList.add('hidden');
        $('report').classList.remove('hidden');

        $('crumb').textContent = 'Strategy report';

        $('report').scrollIntoView({
            behavior: 'smooth'
        });

    } catch (error) {
        toast(error.message);
    }
}

// ======================================================
// START
// ======================================================



// ======================================================
// FIX: EXAMPLE BUTTONS FILL ALL INPUTS
// ======================================================

document.addEventListener('DOMContentLoaded', () => {

    document.querySelectorAll('[data-example]').forEach(button => {

        button.addEventListener('click', function () {

            const values = {
                idea: this.getAttribute('data-example'),
                industry: this.getAttribute('data-industry'),
                target: this.getAttribute('data-target'),
                location: this.getAttribute('data-location'),
                budget: this.getAttribute('data-budget'),
                context: this.getAttribute('data-context')
            };

            Object.keys(values).forEach(id => {

                const input = document.getElementById(id);

                if (input) {
                    input.value = values[id] || '';

                    input.dispatchEvent(new Event('input', {
                        bubbles: true
                    }));

                    input.dispatchEvent(new Event('change', {
                        bubbles: true
                    }));
                }

            });

            alert('Example loaded successfully!');

        });

    });

});
