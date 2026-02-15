import requests

# API
url = "https://api.chucknorris.io/jokes/random"

# petición GET
response = requests.get(url)

# Transformamos la respuesta en JSON
data = response.json()

# resultado
print(data["value"])
