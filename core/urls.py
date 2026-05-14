from django.urls import path
from core import views

urlpatterns = [
    path('', views.get_event_form, name="set_event"),    
]