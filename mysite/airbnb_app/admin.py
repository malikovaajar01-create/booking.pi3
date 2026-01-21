from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Property, City, Rules, UserProfile, Booking, Review, PropertyImg

class PropertyImgInline(admin.TabularInline):
    model = PropertyImg
    extra = 1

@admin.register(Property)
class PropertyAdmin(TranslationAdmin):
    inlines = [PropertyImgInline]
    list_display = ('title', 'city', 'price_per_night', 'owner')
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

@admin.register(City)
class CityAdmin(TranslationAdmin):
    list_display = ('city_name',)

@admin.register(Rules)
class RulesAdmin(TranslationAdmin):
    list_display = ('rules_name',)


admin.site.register(UserProfile)
admin.site.register(Booking)
admin.site.register(Review)