from django.db import models

# Create your models here.

class PanCardDetails(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    cardNumber = models.CharField(max_length=100)
    phoneNum = models.IntegerField()
    email = models.CharField(max_length=200)

    def __str__(self):
        return self.name
