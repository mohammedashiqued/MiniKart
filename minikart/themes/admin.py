from django.contrib import admin
from themes.models import SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('id', 'caption', 'banner')
    search_fields = ('caption',)