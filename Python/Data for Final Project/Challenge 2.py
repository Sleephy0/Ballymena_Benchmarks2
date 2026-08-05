import os
import pandas as pd
import numpy as np

np.random.seed(42)

crude_oil = [75.0]
gold = [2000.0]

for i in range(1, 9000):
    oil_change = crude_oil[-1] * np.random.normal(0, 0.003)
    gold_change = gold[-1] * np.random.normal(0, 0.002)

    crude_oil.append(round(crude_oil[-1] + oil_change, 2))
    gold.append(round(gold[-1] + gold_change, 2))

timestamps = pd.date_range(start='2026-01-01', periods=len(crude_oil), freq='30min')

local_gas = [round(3.10 + (oil - 75.0) * 0.04 + np.random.normal(0, 0.01), 2) for oil in crude_oil]
grocery_index = [round(150.00 + (oil - 75.0) * 0.45 + (g - 2000.0) * 0.015 + np.random.normal(0, 0.5), 2) for oil, g in zip(crude_oil, gold)]

df_fintech = pd.DataFrame({
    'Timestamp': timestamps,
    'Crude_Oil_WTI_USD': crude_oil,
    'Gold_USD_Oz': gold,
    'Local_Gas_USD_Gallon': local_gas,
    'Grocery_Basket_USD': grocery_index
})

# Save directly in current folder (or use os.makedirs if running from root directory)
df_fintech.to_csv('fintech_data.csv', index=False)
print("Synthetic fintech data generated and saved successfully.")