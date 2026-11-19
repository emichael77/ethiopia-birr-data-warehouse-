import requests

response = requests.get("https://api.frankfurter.dev/v2/rates.csv?base=etb&providers=nbe&from=2024-10-01")
print(response.status_code)
print(response.text[:100])

