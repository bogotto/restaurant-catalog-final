from django.contrib import admin

from .models import Promotion, RestaurantPhoto


@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ("title", "day", "badge", "is_active", "order")
    list_filter = ("is_active",)
    list_editable = ("is_active", "order")
    search_fields = ("title", "description")


@admin.register(RestaurantPhoto)
class RestaurantPhotoAdmin(admin.ModelAdmin):
    list_display = ("__str__", "caption", "order")
    list_editable = ("order",)
