# weatherapp/urls.py
from django.urls import path
from . import views

# Optional: Set app namespace
app_name = 'weatherapp'

urlpatterns = [
    path('', views.home, name='home'),  # Root URL maps to home view
]
