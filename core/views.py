from django.http import HttpRequest
from django.shortcuts import render
from .forms import EventForm, GuestFormSet

def get_event_form(req: HttpRequest):
    event_form = EventForm()
    guest_formset = GuestFormSet()
    return render(req, "form.html", {"event_form": event_form, "guest_formset": guest_formset})

def set_event(req: HttpRequest):
    event_form = EventForm(req.POST)
    guest_formset = GuestFormSet(req.POST)

    if event_form.is_valid() and guest_formset.is_valid():
        # Собираем все email адреса из формсета в один список, исключая пустые строки
        emails_list = [
            form.cleaned_data.get('emails') 
            for form in guest_formset 
            if form.cleaned_data.get('emails')
        ]

        return render(req, "index.html", {
            # Обращение к проверенным данным идет строго через словарь cleaned_data
            "event_name": event_form.cleaned_data['name'],
            "date": event_form.cleaned_data['date_field'],
            "emails": emails_list,
        })
    
    return render(req, "form.html", {
        "event_form": event_form,
        "guest_formset": guest_formset,
    })