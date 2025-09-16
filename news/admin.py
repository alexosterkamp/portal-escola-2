from django.contrib import admin
<<<<<<< HEAD

# Register your models here.
=======
from .models import News

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("title", "published_at", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title",)
    date_hierarchy = "published_at"
    fields = (
        "title",
        "summary",
        "body",
        "image",
        "url",
        "published_at",
        "is_active",
    )
>>>>>>> 28da568 (versão 2)
