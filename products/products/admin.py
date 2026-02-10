from django.contrib import admin
from .models import Laptop, LaptopImage, LaptopAffiliate


class LaptopImageInline(admin.TabularInline):
    model = LaptopImage
    extra = 1


class LaptopAffiliateInline(admin.TabularInline):
    model = LaptopAffiliate
    extra = 1


@admin.register(Laptop)
class LaptopAdmin(admin.ModelAdmin):
    list_display = ("name", "brand", "base_price", "rating", "market_status")
    list_filter = ("brand", "market_status", "os", "ram_size", "processor_brand")
    search_fields = ("name", "model_number")
    prepopulated_fields = {"slug": ("name", "model_number")}
    inlines = [LaptopImageInline, LaptopAffiliateInline]

    fieldsets = (
        ("Basic Info", {
            "fields": (
                "name", "slug", "brand", "series", "model_number",
                "release_month", "release_year", "market_status"
            )
        }),
        ("Pricing & Rating", {
            "fields": ("base_price", "rating", "rating_percent")
        }),
        ("Operating System", {
            "fields": ("os", "os_type")
        }),
        ("Display", {
            "fields": (
                "display_size", "display_resolution", "display_type",
                "refresh_rate", "brightness", "touchscreen"
            )
        }),
        ("Processor", {
            "fields": (
                "processor_brand", "processor_name", "processor_series",
                "cores", "clock_speed", "cache"
            )
        }),
        ("Memory & Storage", {
            "fields": (
                "ram_size", "ram_type", "ram_speed", "expandable_ram_upto",
                "ssd_size", "hdd_size", "storage_interface"
            )
        }),
        ("Graphics & Battery", {
            "fields": (
                "graphics_brand", "graphics_model", "graphics_memory",
                "battery_capacity", "battery_life", "fast_charging"
            )
        }),
        ("Design & Features", {
            "fields": (
                "weight", "thickness", "colors",
                "usb_type_c", "hdmi", "backlit_keyboard",
                "fingerprint_reader", "face_recognition",
                "is_convertible", "is_gaming"
            )
        }),
        ("Full Specifications (JSON)", {
            "fields": ("full_specifications",)
        }),
        ("SEO", {
            "fields": ("meta_title", "meta_description")
        }),
    )
