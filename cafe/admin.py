from django.contrib import admin
from .models import Booking, ContactMessage, MenuItem, Review


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "date","time" ,"guests", "created_at")
    search_fields = ("name", "email")
    list_filter = ("date", "time")

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "sent_at")
    search_fields = ("name", "email")
    list_filter = ("sent_at",)
    readonly_fields = ("name", "email", "message", "sent_at")

    def short_message(self, obj):
        return obj.message[:50] + "..." if len(obj.message) > 50 else obj.message
    short_message.short_description = "Message Preview"

   
@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("title", "price", "category")
    search_fields = ("title", "description")
    list_filter = ("category",)

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "rating", "created_at", "approved")
    list_editable = ["approved"]
    list_filter = ("rating", "approved", "created_at")
    search_fields = ("customer_name", "comment")


