from django.shortcuts import render          
from google import genai                     
import os                                  

# Se crea el cliente de Gemini usando la API Key guardada en el archivo .env

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

def chat_view(request):
    response_text = ""
    prompt = ""

    if request.method == "POST":
        prompt = request.POST.get("prompt", "")    # Se obtiene el texto que el usuario ha escrito en el chatbot
        
        if prompt:
            response = client.models.generate_content(   # Se envía el mensaje del usuario a la API de Gemini
                model="gemini-2.5-flash",   #  El modelo genera una respuesta automática usando IA
                contents=prompt
            )
            
            response_text = response.text

    return render(
        request,
        "chatbot/chatbot.html",
        {"response": response_text, "prompt": prompt}
    )
