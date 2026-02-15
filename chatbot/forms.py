from django import forms

class PromptForm(forms.Form):
    prompt = forms.CharField(label="Escribe tu pregunta", max_length=500)
