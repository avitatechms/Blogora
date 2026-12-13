from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def login_view(request):
    # return HttpResponse("Login page")
    return render(request, "login.html")

def logout_view(request):
    # return HttpResponse("Logout page")
    return render(request, "logout.html")