from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Company, User


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
    search_fields = ("name",)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Business details", {"fields": ("company", "role", "phone")}),)
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Business details", {"fields": ("company", "role", "phone")}),
    )
    list_display = ("username", "email", "company", "role", "is_staff", "is_active")
    list_filter = ("role", "company", "is_staff", "is_active")
