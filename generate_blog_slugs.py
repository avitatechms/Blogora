
import os
import django

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'Programography_channel_blogify.settings'
)

django.setup()

from blogs.models import Blog
from django.utils.text import slugify

for blog in Blog.objects.filter(slug__isnull=True).order_by('id'):

    base_slug = slugify(blog.title) or f'blog-{blog.id}'
    new_slug = base_slug
    counter = 1

    while Blog.objects.filter(slug=new_slug).exclude(id=blog.id).exists():
        counter += 1
        new_slug = f'{base_slug}-{counter}'

    blog.slug = new_slug
    blog.save(update_fields=['slug'])

    print(f'{blog.title} -> {blog.slug}')

print('\nSlug generation completed!')
