from django.contrib import admin
from .models import Verse,UserQuery


# Register your models here.
@admin.register(Verse)
class VerseAdmin(admin.ModelAdmin):
    list_display = [
        "book",
        "chapter",
        "verse_number",
        "source"
    ]
    fieldsets = [
        (
            None,
            {
                "fields" : [
                    "book",
                    "chapter",
                    "verse_number",
                    "text",
                    "source"
                ]
            }
        )
    ]

    def has_delete_permission(self, request, obj = ...):
        return False

    def has_change_permission(self, request, obj = ...):
        return False