from django.db import models

class Movie(models.Model):
    name = models.CharField(max_length=100)
    director = models.CharField(max_length=100)
    rating = models.FloatField()  # rating out of 10

    def __str__(self):
        return self.name
