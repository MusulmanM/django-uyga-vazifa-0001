from django.contrib import admin
from .models import Telefon
# Register your models here.


class TelefonAdmin(admin.ModelAdmin):
    list_display=['brendi','name','created_at']
    search_fields=['brendi','name','ram','xotira ',]

admin.site.register(Telefon, TelefonAdmin)