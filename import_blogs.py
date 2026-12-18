
import os
import django

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "Programography_channel_blogify.settings"
)

django.setup()

import json
from pathlib import Path
from blogs.models import Blog

# Read the JSON file
file_path = Path(__file__).parent / "sample_blogs_2.json"

with open(file_path, "r", encoding="utf-8") as file:
    blogs_data = json.load(file)

# Get existing slugs and URLs
existing_slugs = set(
    Blog.objects.values_list("slug", flat=True)
)

existing_urls = set(
    Blog.objects.values_list("url", flat=True)
)

# Insert records one by one
for blog_data in blogs_data:

    if blog_data["slug"] in existing_slugs:
        print("Already exists:", blog_data["title"])
        continue

    if blog_data["url"] in existing_urls:
        print("URL already exists:", blog_data["title"])
        continue

    Blog.objects.create(**blog_data)

    existing_slugs.add(blog_data["slug"])
    existing_urls.add(blog_data["url"])

    print("Created:", blog_data["title"])

print("Import process completed!")
