let currentGameData = {};
let trendChartInstance = null;

document.addEventListener('DOMContentLoaded', () => {
    fetchData();
});

// Toggle Hamburger Menu Open/Closed
function toggleMenu() {
    const menu = document.getElementById('dropdownMenu');
    if (menu) {
        menu.classList.toggle('open');
    }
}

// Close dropdown when clicking anywhere outside of it
window.addEventListener('click', function(e) {
    const menu = document.getElementById('dropdownMenu');
    const btn = document.querySelector('.menu-btn');
    if (menu && btn && !menu.contains(e.target) && !btn.contains(e.target)) {
        menu.classList.remove('open');
    }
});

async function fetchData() {
    try {
        const response = await fetch('/api/data');
        const data = await response.json();

        // Populate User Info
        document.getElementById('username-display').innerText = `Hello, ${data.username}!`;
        document.getElementById('level-val').innerText = data.level;
        document.getElementById('streak-val').innerText = data.streak;
        document.getElementById('lesson-text').innerText = data.info;

        // Populate Game Data
        currentGameData = data.game;
        document.getElementById('game-year').innerText = currentGameData.year;
        document.getElementById('oil-val').innerText = `$${currentGameData.oil_price.toFixed(2)}`;
        document.getElementById('grocery-val').innerText = `$${currentGameData.grocery_price.toFixed(2)}`;

        // Populate Progress Bar
        document.getElementById('progress-fill').style.width = `${data.unlocked_progress}%`;

        // Render Graph
        renderChart(data.chart_history);

    } catch (error) {
        console.error('Error fetching data:', error);
        const lessonText = document.getElementById('lesson-text');
        if (lessonText) {
            lessonText.innerText = 'Failed to sync with server.';
        }
    }
}

function renderChart(history) {
    const canvas = document.getElementById('trendChart');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    const years = history.map(item => item.year);
    const oilPrices = history.map(item => item.oil);
    const groceryPrices = history.map(item => item.groceries);

    if (trendChartInstance) {
        trendChartInstance.destroy();
    }

    trendChartInstance = new Chart(ctx, {
        type: 'line',
        data: {
            labels: years,
            datasets: [
                {
                    label: 'Crude Oil ($/bbl)',
                    data: oilPrices,
                    borderColor: '#00d2ff',
                    backgroundColor: 'rgba(0, 210, 255, 0.1)',
                    tension: 0.3,
                    fill: true
                },
                {
                    label: 'Groceries ($)',
                    data: groceryPrices,
                    borderColor: '#ffffff',
                    backgroundColor: 'rgba(255, 255, 255, 0.05)',
                    tension: 0.3,
                    fill: false
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    labels: { color: '#94a3b8', font: { size: 11 } }
                }
            },
            scales: {
                x: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } },
                y: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } }
            }
        }
    });
}

function makeGuess(userChoice) {
    const feedbackEl = document.getElementById('game-feedback');
    const buttonsEl = document.getElementById('game-buttons');
    const nextBtn = document.getElementById('next-round-btn');

    feedbackEl.classList.remove('hidden');

    if (userChoice === currentGameData.correct) {
        feedbackEl.innerText = "CORRECT! 🎉";
        feedbackEl.style.color = "#00d2ff";
    } else {
        feedbackEl.innerText = "INCORRECT. Try the next round!";
        feedbackEl.style.color = "#ff4d4d";
    }

    buttonsEl.classList.add('hidden');
    nextBtn.classList.remove('hidden');
}

function loadNextRound() {
    document.getElementById('game-feedback').classList.add('hidden');
    document.getElementById('game-buttons').classList.remove('hidden');
    document.getElementById('next-round-btn').classList.add('hidden');
    fetchData();
}

// --- Authentication Handlers ---

async function handleLogin(event) {
    event.preventDefault();

    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const errorEl = document.getElementById('auth-error');

    errorEl.classList.add('hidden');

    try {
        const response = await fetch('/api/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });

        if (response.ok) {
            // Redirect to main dashboard
            window.location.href = 'index.html';
        } else {
            errorEl.innerText = "Invalid username or password.";
            errorEl.classList.remove('hidden');
        }
    } catch (error) {
        console.error('Login request failed:', error);
        // Fallback demo behavior for static testing
        if (email && password) {
            window.location.href = 'index.html';
        } else {
            errorEl.innerText = "Connection error. Try guest mode.";
            errorEl.classList.remove('hidden');
        }
    }
}

function loginAsGuest() {
    // Save guest flag in local storage and redirect
    localStorage.setItem('isGuest', 'true');
    window.location.href = 'index.html';
}

async function handleRegister(event) {
    event.preventDefault();

    const username = document.getElementById('reg-username').value;
    const email = document.getElementById('reg-email').value;
    const password = document.getElementById('reg-password').value;
    const errorEl = document.getElementById('auth-error');

    errorEl.classList.add('hidden');

    try {
        const response = await fetch('/api/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, email, password })
        });

        if (response.ok) {
            window.location.href = 'index.html';
        } else {
            errorEl.innerText = "Registration failed. Username or email may already exist.";
            errorEl.classList.remove('hidden');
        }
    } catch (error) {
        console.error('Registration request failed:', error);
        // Fallback for local static testing
        if (username && email && password) {
            localStorage.setItem('username', username);
            window.location.href = 'index.html';
        } else {
            errorEl.innerText = "Connection error. Please try again.";
            errorEl.classList.remove('hidden');
        }
    }
}