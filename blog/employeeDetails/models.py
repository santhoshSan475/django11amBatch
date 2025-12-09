from django.db import models

# Create your models here.

class EmployeeInfo(models.Model):
    empName = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    empId = models.IntegerField()
    designation = models.CharField(max_length=100)

    def __str__(self):
        return self.empName