from django.db import models

class Dealer(models.Model):

    name = models.CharField(max_length=100)

    shop_name = models.CharField(max_length=150)

    phone = models.CharField(max_length=15)

    state = models.CharField(max_length=100)

    district = models.CharField(max_length=100)

    def __str__(self):
        return self.name
