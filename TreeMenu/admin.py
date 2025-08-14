from django.contrib import admin
from mptt.admin import MPTTModelAdmin
from .models import Level


class LevelAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}


admin.site.register(Level, LevelAdmin)
