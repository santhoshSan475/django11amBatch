from django.urls import path
from . import views

urlpatterns = [
   path("",views.getEmployeeDetails,name="empData"),
   path("register/",views.register,name="register"),
   path("sampleForm/",views.sampleForm,name="sample")
]





