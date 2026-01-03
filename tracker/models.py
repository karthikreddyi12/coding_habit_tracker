
from django.db import models

class CodingLog(models.Model):
    date = models.DateField()
    time_spent = models.FloatField()
    topic = models.CharField(max_length=100)
    difficulty = models.CharField(max_length=20)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.date} - {self.topic}"


# Create your models here.
