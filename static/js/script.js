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

// Handle User Login
async function handleLogin(event) {
    console.log("login");
    event.preventDefault();
    
    // Match the HTML element ID 'username' instead of 'email'
    const usernameInput = document.getElementById('username');
    const passwordInput = document.getElementById('password');
    const errorDiv = document.getElementById('auth-error');
    
    if (!usernameInput || !passwordInput) {
        console.error('Login form elements not found.');
        return;
    }
    
    const identifier = usernameInput.value.trim();
    const password = passwordInput.value;
    
    if (errorDiv) {
        errorDiv.classList.add('hidden');
    }

    try {
        const response = await fetch('/api/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username: identifier, password: password })
        });

        const result = await response.json();

        if (response.ok) {
            window.location.href = '/';
        } else {
            if (errorDiv) {
                errorDiv.textContent = result.error || 'Invalid credentials.';
                errorDiv.classList.remove('hidden');
            }
        }
    } catch (err) {
        console.error('Login network error:', err);
        if (errorDiv) {
            errorDiv.textContent = 'An unexpected error occurred. Please try again.';
            errorDiv.classList.remove('hidden');
        }
    }
}
// Handle User Registration
async function handleRegister(event) {
    event.preventDefault();
    
    const username = document.getElementById('reg-username').value.trim();
    const password = document.getElementById('reg-password').value;
    const errorDiv = document.getElementById('auth-error');
    
    errorDiv.classList.add('hidden');

    try {
        const response = await fetch('/api/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username: username, password: password })
        });

        const result = await response.json();

        if (response.ok) {
            window.location.href = '/pricing';
        } else {
            errorDiv.textContent = result.error || 'Registration failed.';
            errorDiv.classList.remove('hidden');
        }
    } catch (err) {
        console.error('Registration network error:', err);
        errorDiv.textContent = 'An unexpected error occurred. Please try again.';
        errorDiv.classList.remove('hidden');
    }
}