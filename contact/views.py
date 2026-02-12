from django.shortcuts import render
from django.http import HttpResponse

def contact_view(request):
    return HttpResponse("This is the contact page.")


# Create your views here.
