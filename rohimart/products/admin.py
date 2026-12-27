from django.contrib import admin
from . models import Product, Shop
from django.utils.html import format_html

# admin.site.register(Product)

admin.site.register(Shop)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)
    ordering = ('-created_at',)

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 80px; height: auto; border-radius: 6px;">',
                obj.image.url
            )
        return "No Image"
    image_preview.short_description = "Preview"
