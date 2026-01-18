from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('about/', views.about),
    path('solutions/', views.solutions),
    path('drivepay/', views.drivepay),
    path('impact/', views.impact),
    path('roadmap/', views.roadmap),
    path('contact/', views.contact),
]
