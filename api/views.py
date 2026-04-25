from rest_framework.generics import ListAPIView
from .serializers import VerseModelSerializer,QARecordModelSerializers
from .models import Verse, QARecord
from django.db.models import Q
from rest_framework.views import APIView
from rest_framework.response import Response
from services.ai_model import predict_all
from rest_framework import status
from drf_spectacular.utils import extend_schema


@extend_schema()
class BibleVerseView(ListAPIView):
    """
    Represents a view for listing Bible verses using a specific serializer and
    queryset filter.

    This class is a derived view that fetches and filters Bible verses from the
    underlying database. It utilizes the `VerseModelSerializer` for serializing
    data and ensures that only verses with the source labeled as "bible" are
    retrieved. It implements standard list functionalities offered by the
    `ListAPIView`.

    """
    serializer_class = VerseModelSerializer

    def get_queryset(self):
        return Verse.objects.filter(source="bible")

class QuranVerseView(ListAPIView):
    """
    Provides a view for retrieving Quran verses.

    This class-based view enables fetching a queryset of Quran verses where
    the source is explicitly set as "quran". It leverages a ListAPIView for
    rendering the serialized data of the queryset. The serializer used for
    the data representation is `VerseModelSerializer`.

    """
    serializer_class = VerseModelSerializer

    def get_queryset(self):
        return Verse.objects.filter(source="quran")

class SearchVerseView(ListAPIView):
    """
    Handles retrieving a list of verses based on query parameters.

    This class-based view allows filtering of verse objects from the database
    based on search terms provided in query parameters such as `q` for text or
    book name and `source` to filter by source.

    """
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
    """
    Handles processing of user-submitted questions, predicting related topics and sources,
    and retrieving relevant verses from the database.

    This class serves as an API endpoint for posting questions. It accepts a question, predicts
    the associated topic and source using pre-trained models, queries the corresponding
    verses from the database, and returns the results.

    """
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
    """
    Provides an API view for retrieving a list of question-answer records.

    This class-based view is built on Django Rest Framework's ListAPIView to enable
    retrieving and displaying a list of QARecord objects. It utilizes the
    QARecordModelSerializers for serialization of the data. The purpose of this
    view is to serve as an endpoint for querying all question-answer data stored
    in the system.
    """
    serializer_class = QARecordModelSerializers

    def get_queryset(self):
        return QARecord.objects.all()