from django.db import models

# Create your models here.
class Service(models.Model):
    service_name = models.CharField(max_length=20)
    service_type = models.CharField(max_length=30)
    service_class = models.CharField(max_length=30)
    service_model = models.CharField(max_length=30)