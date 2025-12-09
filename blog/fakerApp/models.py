from django.db import models

# Create your models here.

class EmployeeData(models.Model):
    empName = models.CharField(max_length=100)
    empId = models.IntegerField()
    phoneNum = models.IntegerField()
    email = models.CharField(max_length=150)

    def __str__(self):
        return self.empName
