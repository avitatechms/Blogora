from django.urls import path

from blogs import views

urlpatterns = [
   path("", views.home, name="home"),
   path("about/", views.about, name="about"),
   path("contact/", views.contact, name="contact"),
   path("services/", views.services, name="services"),
   path("explore/", views.explore, name="explore"),
   # path("blog/<slug:blog_url>/", views.blog_detail, name="blog_detail"),
   path("blog/<slug:identifier>/", views.blog_detail, name="blog_detail"),
   path("tag/<str:tag>/", views.tag_filter, name="tag_filter"),
   path("search/", views.search_blogs, name="search"),
]
