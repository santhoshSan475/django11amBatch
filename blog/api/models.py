from django.db import models

# Create your models here.

class studentsDetail(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    gender = models.CharField(max_length=100)
    group = models.CharField(max_length=100)

    def __str__(self):
        return self.name