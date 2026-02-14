from django.contrib import admin

# Register your models here.
from django.contrib.auth.admin import UserAdmin

from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser, CommonPersonalInformation, UserPersonalInformation



@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = CustomUser

    fieldsets = (
        ("Identification code", {"fields": ("id",)}),
        ("Authentication", {"fields": ("username", "password")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
        ("Access level", {"fields": ("role",)})
    )

    add_fieldsets = (
        ("Identification code", {"fields": ("id",)}),
        ("Authentication", {"fields": ("username", "password1", "password2")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
        ("Access level", {"fields": ("role",)})
    )

    readonly_fields = ("id", "last_login", "date_joined", )

admin.site.register([CommonPersonalInformation, UserPersonalInformation])
