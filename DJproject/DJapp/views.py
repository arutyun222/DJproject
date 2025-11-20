from django.shortcuts import render, redirect
from .forms import UserForm, PassportForm, ContactForm
from .models import User, UserPassport

def user_create(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = UserForm()
    
    return render(request, 'user_form.html', {'form': form})

def passport_create(request):
    if request.method == 'POST':
        form = PassportForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = PassportForm()
    
    return render(request, 'passport_form.html', {'form': form})

def contact_form(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            print(f"Сообщение от {name}: {message}")
            return redirect('success')
    else:
        form = ContactForm()
    
    return render(request, 'contact_form.html', {'form': form})

def success_page(request):
    return render(request, 'success.html')