from django.urls import path
from . import views

urlpatterns = [
    path("",views.getData,name="getData"),
    path("register/",views.createPanDetails,name="registerData"),
    path("update/<int:id>/",views.updateDetails,name="update"),
    path("delete/<int:id>/", views.deleteData, name="delete")

]