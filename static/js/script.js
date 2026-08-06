let currentGameData = {};
let trendChartInstance = null;

document.addEventListener('DOMContentLoaded', () => {
    fetchData();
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
        document.getElementById('lesson-text').innerText = 'Failed to sync with server.';
    }
}

function renderChart(history) {
    const ctx = document.getElementById('trendChart').getContext('2d');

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