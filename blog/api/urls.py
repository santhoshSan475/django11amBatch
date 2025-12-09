from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register("employees",views.EmployeeViewSetInfo,basename="employee")



urlpatterns = [
    # path("students/",views.studentApi, name="student"),
    # path("students/<int:pk>/",views.studentApiLogic,name="logic"),

    # path("employee/",views.EmployeeViewDetail.as_view(),name="employee"),
    # path("employee/<int:pk>/",views.EmployeeMoreInfoView.as_view(),name="employees")
     path("",include(router.urls)),
     path("author/",views.AuthorView.as_view()),
     path("quote/",views.QuoteView.as_view()),
     path("author/<int:pk>/",views.AuthorModelView.as_view()),
     path("quote/<int:pk>/",views.QuoteModelView.as_view()),


]



