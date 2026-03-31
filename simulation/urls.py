from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('etat/', views.etat_traffic),
]