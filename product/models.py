from django.db import models

# Create your models here.



class Product(models.Model):
    company_name = models.CharField(max_length=20)
    company_location = models.CharField(max_length=20)
    product_type = models.CharField(max_length=12)
    company_email = models.EmailField(max_length=50)