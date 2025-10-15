from django.urls import path
from . import views

app_name = 'dashboard1'

urlpatterns = [
    path('', views.dashboard1, name='dashboard1')
]
