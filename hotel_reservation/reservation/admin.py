from django.contrib import admin

from .models import Cart, Reserve, Discount, Payment


# Register your models here.
admin.site.register([Cart, Reserve, Discount, Payment])
