from django import forms
from .models import Customer_details





class Customer_detailsForm(forms.ModelForm):

    class Meta:
        model = Customer_details
        fields = ("customer_name", "phone_number", "payment_type", "amount", "date")