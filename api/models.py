from django.db import models
from django.contrib.auth.models import User


class Verse(models.Model):
    SOURCE_FIELDS = [
        ('bible', 'Bible'),
        ('quran', 'Quran')
    ]
    book = models.CharField(max_length=255)
    chapter = models.IntegerField()
    verse_number = models.IntegerField()
    text = models.TextField()
    source = models.CharField(max_length=25, choices=SOURCE_FIELDS)

    def __str__(self):
        return f"{self.book} {self.chapter}:{self.verse_number} ({self.source})"


class UserQuery(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    question = models.TextField()
    answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.question[:50]} - {self.answer[:50]}"