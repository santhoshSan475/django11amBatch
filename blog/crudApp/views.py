from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import PanCardDetails
from .forms import PanCardForm
# Create your views here.


def getData(request):
    data = PanCardDetails.objects.all()
    return render(request,"crudApp/Table.html",{"data":data})


def createPanDetails(request):
    if request.method == "POST":
        form = PanCardForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/crudApp/")
        return ("<h1>something went wrong!</h1>")
    form = PanCardForm
    return render(request,"crudApp/createData.html",{"form":form})


def updateDetails(request,id):
    panCardData = PanCardDetails.objects.get(id = id)
    if request.method == "POST":
        form = PanCardForm(request.POST,instance=panCardData)
        if form.is_valid():
            form.save()
            return redirect("/crudApp/")
        else:
            return HttpResponse("<h1>something went wrong!</h1>")
    form = PanCardForm
    return render(request,"crudApp/createData.html",{"form":form})


def deleteData(request,id):
    panCardData = PanCardDetails.objects.get(id = id)
    panCardData.delete()
    return redirect("/crudApp/")





