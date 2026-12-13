from django.contrib import admin
from .models import Blog

# Register your models here.


admin.site.register(Blog)


# =======================================================================================
# =======================================================================================

# from django.contrib import admin
# from .models import Blog

# @admin.register(Blog)
# class BlogAdmin(admin.ModelAdmin):

#     list_display = (
#         'title',
#         'category',
#         'author',
#         'date',
#         'read_time',
#     )

#     list_filter = ('category', 'date')

#     search_fields = ('title', 'author', 'category')

#     prepopulated_fields = {
#         'url': ('title',)
#     }
    
#     list_per_page = 4

#     ordering = ('-created_at',)