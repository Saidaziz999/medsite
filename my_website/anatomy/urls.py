from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-organ/', views.add_organ, name='add_organ'),
]