from django import forms
from .models import User, UserPassport

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите имя'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Введите email'}),
        }

class PassportForm(forms.ModelForm):
    class Meta:
        model = UserPassport
        fields = ['user', 'passport_number', 'issued_by', 'issue_date']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-control'}),
            'passport_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Номер паспорта'}),
            'issued_by': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Кем выдан'}),
            'issue_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100, 
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ваше имя'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Ваш email'})
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Ваше сообщение', 'rows': 4})
    )