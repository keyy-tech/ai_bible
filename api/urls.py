from django.urls import path
from .views import BibleVerseView, QuranVerseView, SearchVerseView,AskAIView,UserQueryAnswers,AskQuestionView

urlpatterns = [
    path("verses/bible/",BibleVerseView.as_view()),
    path("verses/quran/",QuranVerseView.as_view()),
    path("search/",SearchVerseView.as_view()),
    path("ask-ai/",AskAIView.as_view()),
    path("user-query-answers/",UserQueryAnswers.as_view()),
    path("ask/", AskQuestionView.as_view()),
]