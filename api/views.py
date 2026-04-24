from rest_framework.generics import ListAPIView
from .serializers import VerseModelSerializer,QARecordModelSerializers
from .models import Verse, QARecord
from django.db.models import Q
from rest_framework.views import APIView
from rest_framework.response import Response
from services.ai_model import predict_all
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

        # validate input
        if not question:
            return Response(
                {"error": "question is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 🔥 Predict topic + source from models
        result = predict_all(question)

        topic = result["topic"]
        source = result["source"]

        # 🔥 Query database
        if source == "both":
            verses = Verse.objects.filter(topic=topic)
        else:
            verses = Verse.objects.filter(
                topic=topic,
                source=source
            )

        # optional limit
        verses = verses[:10]

        # build response
        data = [
            {
                "book": v.book,
                "chapter": v.chapter,
                "verse": v.verse_number,
                "text": v.text,
                "source": v.source,
                "topic": v.topic
            }
            for v in verses
        ]

        return Response({
            "question": question,
            "predicted_topic": topic,
            "predicted_source": source,
            "total_results": len(data),
            "verses": data
        }, status=status.HTTP_200_OK)

class UserQueryAnswers(ListAPIView):
    serializer_class = QARecordModelSerializers

    def get_queryset(self):
        return QARecord.objects.all()