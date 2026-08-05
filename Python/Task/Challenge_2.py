"""
CAPSTONE CHALLENGE 2: Live Crypto Price Aggregator
Skills Tested: API Consumption, Unpacking, Functions, Dictionaries, f-Strings

Tasks:
1. Query the free CoinGecko public API:
   URL: "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd,gbp"
2. Implement robust exception handling for timeouts or network failures.
3. Write a function `format_crypto_data(**data)` that unpacks the dictionary response.
4. Output a clean dashboard table displaying prices in both USD and GBP, along with 
   a highlighted conversion ratio (USD/GBP).
"""

import requests
