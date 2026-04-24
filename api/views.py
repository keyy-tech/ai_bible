from rest_framework.generics import ListAPIView
from .serializers import VerseModelSerializer,QARecordModelSerializers
from .models import Verse, QARecord
from django.db.models import Q
from rest_framework.views import APIView
from rest_framework.response import Response
from services.ai_model import predict_topic
from rest_framework import status, request


class BibleVerseView(ListAPIView):
    serializer_class = VerseModelSerializer

    def get_queryset(self):
        return Verse.objects.filter(source="bible")

class QuranVerseView(ListAPIView):
    serializer_class = VerseModelSerializer

    def get_queryset(self):
        return Verse.objects.filter(source="quran")


class SearchVerseView(ListAPIView):
    serializer_class = VerseModelSerializer

    def get_queryset(self):
        query = self.request.query_params.get('q')
        source = self.request.query_params.get('source')

        queryset = Verse.objects.all()

        if query:
            queryset = queryset.filter(
                Q(text__icontains=query) |
                Q(book__icontains=query)
            )

        if source:
            queryset = queryset.filter(source=source)

        return queryset



class AskAIView(APIView):

    def post(self, request):
        question = request.data.get("question")

        topic = predict_topic(question)

        # 🔥 DETECT SOURCE FROM QUESTION
        q_lower = question.lower()

        if "quran" in q_lower:
            source = "quran"
        elif "bible" in q_lower:
            source = "bible"
        else:
            source = "both"

        # 🔥 FILTER BASED ON SOURCE
        if source == "both":
            verses = Verse.objects.filter(topic=topic)
        else:
            verses = Verse.objects.filter(topic=topic, source=source)

        # build response
        data = [
            {
                "book": v.book,
                "chapter": v.chapter,
                "verse": v.verse_number,
                "text": v.text,
                "source": v.source
            }
            for v in verses
        ]

        return Response({
            "question": question,
            "topic": topic,
            "source": source,
            "verses": data
        })

class UserQueryAnswers(ListAPIView):
    serializer_class = QARecordModelSerializers

    def get_queryset(self):
        return QARecord.objects.all()