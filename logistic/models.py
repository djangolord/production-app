from django.db import models

# Create your models here.



class Logistic(models.Model):
    customer_name = models.CharField(max_length=20)
    package = models.CharField(max_length=20)
    price = models.CharField(max_length=12)
    date_delivered = models.DateTimeField(default='')