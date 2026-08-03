from django.db import models

# Create your models here.



class RiderDetails(models.Model):
    rider_name = models.CharField(max_length=20)
    rider_gender = models.CharField(max_length=20)
    rider_id = models.CharField(max_length=20)
    rider_location = models.CharField(max_length=30)
    rider_tracking_code = models.CharField(max_length=20)
