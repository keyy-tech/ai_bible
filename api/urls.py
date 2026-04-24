from django.urls import path
from .views import BibleVerseView, QuranVerseView, SearchVerseView

urlpatterns = [
    path("verses/bible/",BibleVerseView.as_view()),
    path("verses/quran/",QuranVerseView.as_view()),
    path("search/",SearchVerseView.as_view()),
]