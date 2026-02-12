from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to the Home Page!")

def add(request):
    return HttpResponse("Add task executed successfully!")

def delete(request):
    return HttpResponse("Delete task executed successfully!")

def update(request):
    return HttpResponse("Update operation executed successfully!")


# Create your views here.
