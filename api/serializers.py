from rest_framework import serializers
from .models import Verse,UserQuery


class VerseModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Verse
        fields = [
            "book",
            "chapter",
            "verse_number",
            "text",
            "source"
        ]


