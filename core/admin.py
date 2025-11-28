from django.contrib import admin
from .models import Product, Category

# Product Admin
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "stock", "category", "created_at")
    prepopulated_fields = {"slug": ("name",)}
    list_filter = ("category", "created_at")
    search_fields = ("name", "description")

# Category Admin

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)

from django.contrib import admin
from .models import ExtraService

@admin.register(ExtraService)
class ExtraServiceAdmin(admin.ModelAdmin):
    list_display = ("title",)
    search_fields = ("title",)

    from django.contrib import admin
from .models import SupplierRegion

@admin.register(SupplierRegion)
class SupplierRegionAdmin(admin.ModelAdmin):
    list_display = ("country_name", "domain")
    search_fields = ("country_name", "domain")


from django.contrib import admin
from .models import Banner

admin.site.register(Banner)
