from rest_framework import serializers
from .models import Verse,QARecord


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


class QARecordModelSerializers(serializers.ModelSerializer):
    class Meta:
        model = QARecord
        fields = [
            "question",
            "topic",
            "answer",
            "source"
        ]

class QuestionSerializer(serializers.Serializer):
    question = serializers.CharField()