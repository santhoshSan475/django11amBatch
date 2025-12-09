from django.shortcuts import render

# Create your views here.


def electronics(request):
    return render(request,"secondApp/electronicsData.html")


def electronicAmt(request):
    Laptop = int(request.GET.get("laptop"))
    mobiles = int(request.GET.get("mobiles"))
    computer = int(request.GET.get("computer"))
    fridge = int(request.GET.get("fridge"))
    television = int(request.GET.get("television"))
    ac = int(request.GET.get("ac"))
    total = Laptop +mobiles+computer+fridge+television+ac
    return render(request,"secondApp/electronicAmount.html",{"total":total})