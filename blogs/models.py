
from django.db import models


# Create your models here.


class Blog(models.Model):

    CATEGORY_CHOICES = [
        ('Technology', 'Technology'),
        ('Business', 'Business'),
        ('Travel', 'Travel'),
        ('Lifestyle', 'Lifestyle'),
        ('Programming', 'Programming'),
        ('Education', 'Education'),
    ]

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    title = models.CharField(max_length=255)

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES
    )

    tags = models.CharField(
        max_length=500,
        blank=True,
        help_text="Enter tags separated by commas."
    )

    image = models.URLField(max_length=500)

    description = models.TextField()

    # New: full article content
    content = models.TextField(blank=True, default='')

    author = models.CharField(max_length=150)

    author_image = models.URLField(max_length=500)

    date = models.DateField(auto_now_add=True)

    read_time = models.PositiveIntegerField(default=5)

    # Keep the original URL identifiers unchanged
    url = models.SlugField(unique=True)

    slug = models.SlugField(
    max_length=255,
    unique=True,
    null=True,
    blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    # New: publishing status
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='published'
    )

    # New: last modification timestamp
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
