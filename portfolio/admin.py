from django.contrib import admin
from .models import (
    ServiceCategory, Service, Stylist,
    PortfolioItem, Testimonial, BookingRequest
)


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'duration_minutes', 'is_featured')
    list_filter = ('category', 'is_featured')
    search_fields = ('name', 'description')


@admin.register(Stylist)
class StylistAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'instagram_handle')


@admin.register(PortfolioItem)
class PortfolioItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'stylist', 'created_at')
    list_filter = ('category', 'stylist')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'service_taken', 'rating')


@admin.register(BookingRequest)
class BookingRequestAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'phone', 'service', 'preferred_date', 'preferred_time', 'status')
    list_filter = ('status', 'preferred_date')
    list_editable = ('status',)
    search_fields = ('client_name', 'phone', 'email')