from django.contrib import admin
from .models import Category, CatalogItem

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ("name",)

@admin.register(CatalogItem)
class CatalogItemAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "category", "status", "created_at")
    list_filter = ("status", "category")
    search_fields = ("title", "description")
