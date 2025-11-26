import requests
import csv


# Descarga los precios de Binance
url = "https://api.binance.com/api/v3/ticker/price"
response = requests.get(url)
data = response.json()

# Escribe los datos en 'binance_prices.csv'
with open(r"C:\Users\Zaleao\Documents\LibreO\binance_prices.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["symbol", "price"])  # Cabecera
    for item in data:
        writer.writerow([item["symbol"], item["price"]])

print("¡Archivo binance_prices.csv creado correctamente!")
