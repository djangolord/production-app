from .models import ProDetails
from django import forms


class ProDetailsForm(forms.ModelForm):

    class Meta:
        model = ProDetails
        fields = ("pro_name", "phone_number", "location", "pro_fee", "availability")