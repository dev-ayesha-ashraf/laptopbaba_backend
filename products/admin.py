from django.contrib import admin
from .models import (Laptop, LaptopImage, LaptopAffiliate, PerformanceSpecs,
                     DisplaySpecs, DesignSpecs, StorageSpecs, BatterySpecs,
                     GeneralSpecs)

class LaptopImageInline(admin.TabularInline):
    model = LaptopImage
    extra = 1

class LaptopAffiliateInline(admin.TabularInline):
    model = LaptopAffiliate
    extra = 1

class PerformanceSpecsInline(admin.StackedInline):
    model = PerformanceSpecs
    extra = 0

class DisplaySpecsInline(admin.StackedInline):
    model = DisplaySpecs
    extra = 0

class DesignSpecsInline(admin.StackedInline):
    model = DesignSpecs
    extra = 0

class StorageSpecsInline(admin.StackedInline):
    model = StorageSpecs
    extra = 0

class BatterySpecsInline(admin.StackedInline):
    model = BatterySpecs
    extra = 0

class GeneralSpecsInline(admin.StackedInline):
    model = GeneralSpecs
    extra = 0

@admin.register(Laptop)
class LaptopAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'series', 'release_date', 'os', 'rating', 'color', 'stock_available')
    search_fields = ('name', 'brand', 'model_number')
    list_filter = ('brand', 'os', 'stock_available', 'release_date')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'brand', 'model_number', 'series', 'color')
        }),
        ('System Information', {
            'fields': ('os', 'release_date')
        }),
        ('Ratings & Availability', {
            'fields': ('rating', 'user_rating_count', 'stock_available', 'available_in_stores')
        }),
    )
    readonly_fields = ('slug',)
    inlines = [PerformanceSpecsInline, DisplaySpecsInline, DesignSpecsInline, 
               StorageSpecsInline, BatterySpecsInline, GeneralSpecsInline,
               LaptopImageInline, LaptopAffiliateInline]


