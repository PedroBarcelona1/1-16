from django.shortcuts import render
import requests

def random_joke(request):
    url = "https://api.chucknorris.io/jokes/random"
    response = requests.get(url)
    data = response.json()
    # Guarda el chiste
    joke = data.get("value", "No joke found")
    return render(request, "chucknorris/joke.html", {"joke": joke})
