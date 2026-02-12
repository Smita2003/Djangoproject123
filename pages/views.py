from django.shortcuts import render
from django.http import HttpResponse

def about(Request):
    return HttpResponse("About us: this is our first view of App pages")
def ceo(request):
    return HttpResponse("CEO :XYZ is a CEO OF our company and..........")
def md(request):
    return HttpResponse("MD:ST is MD of our new company")
def partners(request):
    return HttpResponse("Partners:ST and VT are  MDpartners of our new company")

# Create your views here.
