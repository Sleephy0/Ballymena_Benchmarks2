import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

timestamps = pd.date_range(start='2026-01-01', periods=672, freq='30min')

wheat_price = 300.00
copper_price = 4.00
port_delays = 5

data = []

events = [
    "Normal Operations",
    "Minor Port Congestion",
    "Reginal Export Ban Announced",
    "Suez Canal Logistics Bottleneck",
    "Severe Fuel SUrcharge Imposed"
]

for i, ts in enumerate(timestamps):
    if i < 336:
        event = "Normal Operations" if random.random() > 0.2 else "Minor Port Congestion"
        wheat_price += np.random.normal(0, 0.3)
        copper_price += np.random.normal(0, 0.005)
        port_delays = max(2, int(port_delays + np.random.normal(0, 0.2)))
    else:
        event = random.choice(events[2:])
        wheat_price += np.random.normal(0.4, 0.8)
        copper_price += np.random.normal(0.01, 0.02)
        port_delays = min(45, int(port_delays + np.random.normal(0.5, 0.5)))

    if port_delays > 20 or wheat_price >350.0 or copper_price > 4.5:
        plan_b = "Critical: Activate Alternative Sourcing"
    elif port_delays > 10:
        plan_b = "Warning: Monitor Regional Suppliers"
    else:
        plan_b = "Normal: Standard Supply Chain Operations"

    data.append({
        'Timestamp': ts,
        'Wheat_Price_USD_Ton': round(wheat_price, 2),
        'Copper_Price_USD_Lb': round(copper_price, 2),
        'Port_Delays_Days': port_delays,
        'Event': event,
        'Plan_B_Recommendation': plan_b
    })

df_supply_chain = pd.DataFrame(data)
df_supply_chain.to_csv('supply_chain_data.csv', index=False)
print("Synthetic supply chain data generated and saved successfully.")