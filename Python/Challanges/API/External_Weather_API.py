"""
CHALLENGE 2: External Weather API Client (Requests)
Write a Python script that consumes a public weather/geolocation API:
1. Target URL: "https://api.open-meteo.com/v1/forecast?latitude=51.5074&longitude=-0.1278&current_weather=true" (London)
2. Use `requests.get()` with a 5-second timeout.
3. Handle potential connection/HTTP errors cleanly using try-except.
4. Parse the JSON response and print the current temperature and windspeed.
"""