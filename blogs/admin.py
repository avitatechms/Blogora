
from django.contrib import admin
from .models import Blog


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'author',
        'status',
        'date',
        'updated_at',
    )

    list_filter = (
        'category',
        'status',
    )

    search_fields = (
        'title',
        'description',
        'content',
        'author',
    )

    readonly_fields = (
        'date',
        'created_at',
        'updated_at',
    )

    ordering = ('-created_at',)

    fieldsets = (
        ('Article Information', {
            'fields': (
                'title',
                'category',
                'tags',
                'status',
                'url',
                'slug',
            )
        }),

        ('Article Images', {
            'fields': (
                'image',
                'author_image',
            )
        }),

        ('Article Text', {
            'fields': (
                'description',
                'content',
            )
        }),

        ('Author Information', {
            'fields': (
                'author',
                'read_time',
            )
        }),

        ('Dates', {
            'fields': (
                'date',
                'created_at',
                'updated_at',
            )
        }),
    )



# =======================================================================================
# =======================================================================================

# ver-1
# from django.contrib import admin
# from .models import Blog

# # Register your models here.


# admin.site.register(Blog)


# =======================================================================================
# =======================================================================================
# ver-2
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
