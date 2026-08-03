from django import forms

from .models import Logistic


class LogisticForm(forms.ModelForm):

    class Meta:
        model = Logistic
        fields = ("customer_name", "package", "price", "date_delivered")