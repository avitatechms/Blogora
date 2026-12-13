from django.urls import path
from . import views
from books import views



urlpatterns = [
   path("pythonbooks/", views.pythonbooks, name="pythonbooks"),
   path("djangobooks/", views.djangobooks, name="djangobooks"),
]