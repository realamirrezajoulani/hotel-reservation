from django.contrib import admin

from .models import PreparingRoom, RoomAttribute, Room, Attribute, RoomType, Hotel


# Register your models here.
admin.site.register([PreparingRoom, RoomAttribute, Room, Attribute, RoomType, Hotel])
