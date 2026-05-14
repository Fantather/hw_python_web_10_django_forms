from django import forms
from django.forms import widgets

class EventForm(forms.Form):
    name = forms.CharField(label="Event name", widget=widgets.TextInput(attrs={
        "class": "validate"
    }))
    date_field = forms.DateField(label="Date", widget=widgets.DateInput(attrs={
        "class": "datepicker"
    }))

class GuestForm(forms.Form):
    emails = forms.EmailField(label="Emails", widget=widgets.EmailInput(attrs={
        "class": "validate"
    }))