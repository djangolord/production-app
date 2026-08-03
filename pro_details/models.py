from django.db import models

# Create your models here.



class ProDetails(models.Model):
    pro_name = models.CharField(max_length=20)
    phone_number = models.CharField(max_length=20)
    location = models.CharField(max_length=12)
    pro_fee = models.CharField(max_length=12)
    availability = models.CharField(max_length=30)