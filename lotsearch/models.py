# models.py
from django.db import models


class LotEntry(models.Model):
    date = models.DateField()
    customer = models.CharField(max_length=100)
    lot_number = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.date} - {self.customer} - {self.lot_number}"
