from django.urls import path
from .views import gemin

urlpatterns = [
    path('',gemin),
]