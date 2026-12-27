from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    name = "Arslan"
    return render(request, 'home.html', {"name": name})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

