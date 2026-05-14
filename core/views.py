from django.http import HttpRequest
from django.shortcuts import render
from .forms import EventForm, GuestForm

# Create your views here.
def get_event_form(req:HttpRequest):
    event_form = EventForm()
    guest_form = GuestForm()
    return render(req, "form.html", {"event_form": event_form, "guest_form": guest_form})

def set_event(req:HttpRequest):
    pass