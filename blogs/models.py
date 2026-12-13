
from django.db import models

# Create your models here.
# ('database_value', 'display_value')
# First value: What Django stores in the database.
# Second value: What the user sees in the dropdown menu.

from django.db import models

class Blog(models.Model):

    CATEGORY_CHOICES = [
        ('Technology', 'Technology'),
        ('Business', 'Business'),
        ('Travel', 'Travel'),
        ('Lifestyle', 'Lifestyle'),
        ('Programming', 'Programming'),
        ('Education', 'Education'),
    ]

    title = models.CharField(max_length=255)

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES
    )

    image = models.URLField(max_length=500)

    description = models.TextField()

    author = models.CharField(max_length=150)

    author_image = models.URLField(max_length=500)

    date = models.DateField(auto_now_add=True)

    read_time = models.PositiveIntegerField(default=5)

    url = models.SlugField(unique=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']