from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.urls import reverse
# Create your views here.

def welcomeScript(request):
    return HttpResponse("<h1>Welcome to Django</h1>")

def random(request):
    html = ("<h1>Hello guys</h1>"
            "<p>hope you're doing well</p>")

    return HttpResponse(html)

def dynamic(request,id):
    return HttpResponse(f"Hello students, My Id is {id} ")

def myPage(request):
    return redirect(reverse("mycart"))

def myCart(request):
    return HttpResponse("You're in cart page")


def homePage(request):
    composer = {
        "name":"Harris Jayaraj",
        "value":"Indian Music composer",
        "title":"music",
        "description":"J. Harris Jayaraj is an Indian composer from Tamil Nadu. He composes soundtracks predominantly for Tamil films, while also having composed for a few films in Telugu. He has also worked on a few Hindi films that were remakes of his Tamil films"
    }
    return render(request,"myFirstApp/homePage.html",composer)

def aboutPage(request):
    return render(request,"myFirstApp/about.html",)






