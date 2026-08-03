from django.db import models

# Create your models here.



class Customer_details(models.Model):
    customer_name = models.CharField(max_length=20)
    phone_number = models.CharField(max_length=20)
    payment_type = models.CharField(max_length=12)
    amount = models.CharField(max_length=12)
    date = models.DateTimeField(default='')