from django.urls import path
from core import views

urlpatterns = [
    path('', views.get_event_form, name="get_event_form"),    
    path('set/', views.set_event, name="set_event"),    
]