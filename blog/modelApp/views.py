from django.shortcuts import render
from .models import EmployeeDetails
from .forms import registerForm,SampleForm

# Create your views here.

def getEmployeeDetails(request):
    empData = EmployeeDetails.objects.all()
    return render(request,"modelApp/employeeDetails.html",{"empData":empData})


def register(request):
    form = registerForm
    return render(request,"modelApp/registerForm.html",{"form":form})


def sampleForm(request):
    form = SampleForm
    return render(request,"modelApp/sampleForm.html",{"form":form})