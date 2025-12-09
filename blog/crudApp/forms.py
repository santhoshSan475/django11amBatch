from .models import PanCardDetails
from django import forms

class PanCardForm(forms.ModelForm):
    class Meta:
        model = PanCardDetails
        fields = "__all__"

