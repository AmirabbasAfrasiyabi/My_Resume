from django.contrib import admin
from .models import AboutContent


@admin.register(AboutContent)
class AboutContentAdmin(admin.ModelAdmin):
    list_display = ("heading_en", "track", "sort_order", "is_active")
    list_editable = ("sort_order", "is_active")
    list_display_links = ("heading_en",)
    list_filter = ("track", "is_active")
    search_fields = ("heading_en", "heading_fa", "body_en", "body_fa")
    ordering = ("sort_order", "id")
    fieldsets = (
        ("English content", {"fields": ("heading_en", "body_en")}),
        ("Persian content", {"fields": ("heading_fa", "body_fa")}),
        ("Display", {"fields": ("track", "sort_order", "is_active")}),
    )
