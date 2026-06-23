from django.db import models

class Farmer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    land_area = models.FloatField()
    crop_type = models.CharField(max_length=100)

    def __str__(self):
        return self.name
