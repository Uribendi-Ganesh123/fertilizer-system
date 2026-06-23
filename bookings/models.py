from django.db import models
from farmers.models import Farmer
from fertilizers.models import Fertilizer

class Booking(models.Model):

    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    fertilizer = models.ForeignKey(Fertilizer, on_delete=models.CASCADE)

    quantity = models.IntegerField()

    status = models.CharField(
        max_length=20,
        default="Pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.farmer.name} - {self.fertilizer.name}"
