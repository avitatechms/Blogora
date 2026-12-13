from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def pythonbooks(request):
    return HttpResponse("This is the Python Books page.")

def djangobooks(request):
    return HttpResponse("This is the Django Books page.")