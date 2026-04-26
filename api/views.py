from rest_framework.generics import ListAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.db.models import Q

from drf_spectacular.utils import extend_schema, OpenApiExample

from .models import Verse, QARecord
from .serializers import VerseModelSerializer, QARecordModelSerializers, QuestionSerializer

from services.ai_model import predict_all
from ml.pipeline import answer_question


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

@extend_schema(
    summary="Fast Mode (ML + Retrieval Only)",
    description="Returns topic, source prediction and relevant verses (no LLM explanation).",
    request=QuestionSerializer,
)
class AskAIView(APIView):

    def post(self, request):

        serializer = QuestionSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        question = serializer.validated_data["question"]

        # ML prediction
        result = predict_all(question)

        topic = result["topic"]
        source = result["source"]

        # DB retrieval
        if source == "both":
            verses = Verse.objects.filter(topic=topic)
        else:
            verses = Verse.objects.filter(topic=topic, source=source)

        verses = verses[:5]

        data = [
            {
                "book": v.book,
                "chapter": v.chapter,
                "verse": v.verse_number,
                "text": v.text,
                "source": v.source,
                "topic": v.topic,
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


@extend_schema(
    summary="Smart AI Mode (RAG + LLM Explanation)",
    description="Uses retrieval + LLM to generate full explanation from verses.",
    request=QuestionSerializer,
)
class AskQuestionView(APIView):

    def post(self, request):

        serializer = QuestionSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        question = serializer.validated_data["question"]

        # FULL AI PIPELINE
        result = answer_question(question)

        return Response(result, status=status.HTTP_200_OK)


class UserQueryAnswers(ListAPIView):
    serializer_class = QARecordModelSerializers

    def get_queryset(self):
        return QARecord.objects.all()