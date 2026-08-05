document.addEventListener('DOMContentLoaded', () => {
    fetchData();
});

async function fetchData() {
    try {
        const response = await fetch('/api/data');
        const data = await response.json();

        // Update DOM elements with backend data
        document.getElementById('lesson-text').innerText = data.info;
        document.getElementById('oil-val').innerText = `$${data.crude_oil_price}/bbl`;
        document.getElementById('gold-val').innerText = `$${data.gold_price}/oz`;

    } catch (error) {
        console.error('Error fetching data:', error);
        document.getElementById('lesson-text').innerText = 'Failed to load content from server.';
    }
}