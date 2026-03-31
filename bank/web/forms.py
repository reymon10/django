from django import forms

class PersonForm(forms.Form):
    name = forms.CharField(max_length=100)
    gender = forms.CharField(max_length=20)
    address = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=20)
    identificationNumber = forms.CharField(max_length=10)

class CustomerForm(forms.Form):
    state = forms.BooleanField(required=False)
    password = forms.CharField(widget=forms.PasswordInput)
