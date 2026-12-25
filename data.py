import os
import pandas as pd
import json

os.makedirs("input_data", exist_ok=True)

# plik CSV 
df_sprzedaz = pd.DataFrame({
    'order_date': ['2024-05-01', '2024-05-02'],
    'product_name': ['Laptop', 'Myszka'],
    'qty': [1, 5],
    'unit_price': [3000.00, 50.00]
})

df_sprzedaz.to_csv("input_data/sprzedaz_maj.csv", index=False)

# plik JSON 
dane_marketing = [
    {"campaign": "Google Ads", "cost": 150.00, "day": "2024-05-05"},
    {"campaign": "Facebook", "cost": 200.50, "day": "2024-05-06"}
]

with open("input_data/ads_costs.json", "w") as f:
    json.dump(dane_marketing, f)

# plik PDF 

with open("input_data/faktura_pge.pdf", "wb") as f:
    f.write(b"%PDF-1.4 mock content")

print("Dane testowe zostały wygenerowane w folderze 'input_data'.")