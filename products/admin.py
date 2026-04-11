from django.contrib import admin
from .models import Category, Occasion, Product, ProductImage


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = (
        "image_url",
        "alt_text",
        "photographer_name",
        "photographer_url",
        "unsplash_url",
        "is_main",
        "sort_order",
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Occasion)
class OccasionAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "category",
        "price",
        "stock",
        "is_available",
        "is_featured",
        "created_at",
    )
    list_filter = (
        "category",
        "is_available",
        "is_featured",
        "created_at",
    )
    search_fields = ("name", "short_description", "description")
    list_editable = ("price", "stock", "is_available", "is_featured")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProductImageInline]


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "is_main", "sort_order", "photographer_name")
    list_filter = ("is_main", "product")