from django.urls import path
from . import views
urlpatterns = [
    path("",views.electronics,name="elect"),
    path("eAmount/",views.electronicAmt,name="amount")
]