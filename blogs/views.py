from django.shortcuts import render
from django.http import HttpResponse

from blogs.models import Blog

# Create your views here.
# return render(request, 'home.html', {
#     'HTML_VARIABLE_NAME': PYTHON_VARIABLE
# })


def home(request):

    blogs = Blog.objects.all()[:6]  # Fetch the first 7 blog entries from the database

    context = {
        'blogs': blogs,
    }

    return render(request, 'home.html', context)

def about(request):
    # return HttpResponse("About page")
    return render(request, "about.html")

def contact(request):
    return render(request, "contactus.html")

def services(request):
    return render(request, "services.html")

def explore(request):
    return render(request, "explore.html")

