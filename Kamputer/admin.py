from django.contrib import admin
from .models import Kompyuter
# Register your models here.


class KompyuterAdmin(admin.ModelAdmin):
    list_display=['brend','name','created_at']
    search_fields=['brend','name','ram','xotira ',]

admin.site.register(Kompyuter, KompyuterAdmin)