from django.db import models

class Fertilizer(models.Model):
    name = models.CharField(max_length=100)
    fertilizer_type = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.FloatField()
    dealer_name = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.name
