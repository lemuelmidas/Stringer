from django.contrib import admin
from .models import AnalyzedString

@admin.register(AnalyzedString)
class AnalyzedStringAdmin(admin.ModelAdmin):
    list_display = ('id', 'value', 'length', 'is_palindrome')
