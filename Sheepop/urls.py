from django.urls import path
from . import views

urlpatterns = [
    path("", views.main, name = "main"),
    path("home/", views.home, name = "home"),
    path("employer/", views.view_Employer, name = "Manager Employer"),
    path("employer/detailEmployer/<int:id>", views.view_detailEmployer, name = "Detail Employer"),
]
