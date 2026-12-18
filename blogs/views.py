from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from blogs.models import Blog
from django.db.models import Q
from django.core.paginator import Paginator

# Create your views here.

# home
def home(request):
    blogs = Blog.objects.filter(status='published')

    context = {
        'blogs': blogs,
    }

    return render(request, 'home.html', context)

# explore
def explore(request):

    blogs = Blog.objects.filter(status='published')

    category = request.GET.get('category')

    if category:
        blogs = blogs.filter(category=category)

    # Pagination
    paginator = Paginator(blogs, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'blogs': page_obj,
        'page_obj': page_obj,
        'selected_category': category,
    }

    return render(request, "explore.html", context)

# blog_detail
def blog_detail(request, identifier):

    # Get the requested published article. get_object_or_404() retrieves one article directly.
    blog = get_object_or_404(
        Blog,
        slug=identifier,
        status='published'
    )

    tags = [
        tag.strip()
        for tag in blog.tags.split(',')
        if tag.strip()
   ]

    # Find up to three related published articles.
    related_blogs = Blog.objects.filter(
        category=blog.category,
        status='published'
    ).exclude(
        id=blog.id
    )[:3]

    context = {
        'blog': blog,
        'related_blogs': related_blogs,
        'tags': tags,
    }

    return render(request, 'blog_detail.html', context)

# taglink
def tag_filter(request, tag):
    blogs = Blog.objects.filter(status='published')

    matching_blogs = []

    for blog in blogs:
        blog_tags = [
            item.strip().casefold()
            for item in blog.tags.split(',')
            if item.strip()
        ]

        if tag.casefold() in blog_tags:
            matching_blogs.append(blog)

    context = {
        'blogs': matching_blogs,
        'tag': tag,
    }

    return render(request, 'tag_results.html', context)

# search functionality
def search_blogs(request):
    query = request.GET.get('q', '').strip()

    blogs = Blog.objects.filter(status='published')

    if query:
        blogs = blogs.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(content__icontains=query) |
            Q(tags__icontains=query) |
            Q(category__icontains=query)
        )

    paginator = Paginator(blogs, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'blogs': page_obj,
        'query': query,
        'page_obj': page_obj,
    }

    return render(request, 'search_results.html', context)


def about(request):
    # return HttpResponse("About page")
    return render(request, "about.html")

def contact(request):
    return render(request, "contactus.html")

def services(request):
    return render(request, "services.html")






# =====================================================================================
# =====================================================================================

# # from urllib import request

# from django.shortcuts import render, get_object_or_404
# from django.http import HttpResponse


# from blogs.models import Blog

# # Create your views here.
# # return render(request, 'home.html', {
# #     'HTML_VARIABLE_NAME': PYTHON_VARIABLE
# # })


# def home(request):

#     # blogs = Blog.objects.all()[:6]  # Fetch the first 6 blog entries from the database
#     # blogs = Blog.objects.all()
#     blogs = Blog.objects.filter(status='published')

#     context = {
#         'blogs': blogs,
#     }

#     return render(request, 'home.html', context)


# def blog_detail(request, identifier):

#     # for an SEO-friendly slug.
#     blog = Blog.objects.filter(   # filter() returns a collection, even when only one article matches.
#         slug=identifier,
#         status='published'
#     ).first()


#     context = {
#             'blog': blog
#         }
#     return render(request, 'blog_detail.html', context)


# # def blog_detail(request, blog_url):
# #     blog = get_object_or_404(Blog, url=blog_url, status='published')
# #              # blog_url – A URL parameter received from the browser.
# #                 #  get_object_or_404() – Searches for a blog whose url field matches blog_url.

# #     context = {
# #         "blog": blog
# #     }

# #     return render(request, "blog_detail.html", context)

# def about(request):
#     # return HttpResponse("About page")
#     return render(request, "about.html")

# def contact(request):
#     return render(request, "contactus.html")

# def services(request):
#     return render(request, "services.html")

# def explore(request):
#     blogs = Blog.objects.filter(status='published')

#     context = {
#         'blogs': blogs
#     }
#     return render(request, "explore.html", context)

