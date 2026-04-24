from rest_framework.generics import ListAPIView
from .serializers import VerseModelSerializer
from .models import Verse
from django.db.models import Q
from services.ai import interpret_text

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



