from django import forms
from .models import Incident

class IncidentForm(forms.ModelForm):
    class Meta:
        model = Incident
        # Ownership is never accepted from the browser.
        fields = ["title", "description"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Un titre court et précis", "autofocus": True}),
            "description": forms.Textarea(attrs={"rows": 8, "placeholder": "Que s’est-il passé ? Utilisez des données fictives."}),
        }
        help_texts = {
            "title": "3 à 150 caractères.",
            "description": "10 à 5 000 caractères. Pas de mot de passe ni de donnée personnelle.",
        }
