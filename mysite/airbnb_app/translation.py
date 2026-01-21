from modeltranslation.translator import register, TranslationOptions
from .models import Property, City, Rules

@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title', 'descriptions')

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Rules)
class RulesTranslationOptions(TranslationOptions):
    fields = ('rules_name',)