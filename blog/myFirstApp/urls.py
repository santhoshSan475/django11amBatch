from django.urls import path
from . import views

urlpatterns = [
    path("welcome",views.welcomeScript,name="welcome"),
    path("random/",views.random,name="random"),
    path("dynamic/<int:id>/",views.dynamic,name="eName"),
    path("myhome/",views.myPage,name="mypage"),
    path("waiting-list",views.myCart,name="mycart"),
    path("home-page",views.homePage,name="home"),
    path("about-page",views.aboutPage,name="about")
]


