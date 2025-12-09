import os

import django

os.environ.setdefault(key='DJANGO_SETTINGS_MODULE', value='blog.settings')

django.setup()

from fakerApp.models import EmployeeData
from faker import Faker
from random import randint
faker=Faker()

def fakeEmployeeData():
    f_name=faker.name()
    f_empid=randint(a=200, b=999)
    f_ph=randint(a=6000000000, b=9000000000)
    f_email=faker.email()
    emp=EmployeeData.objects.get_or_create(
        empName=f_name,
        empId=f_empid,
        phoneNum=f_ph,
        email=f_email,
    )

for i in range(1,20,1):
    fakeEmployeeData()