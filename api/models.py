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
    topic = models.CharField(max_length=50,default="general")

    def __str__(self):
        return f"{self.book} {self.chapter}:{self.verse_number} ({self.source})"


class QARecord(models.Model):
    question = models.TextField()
    answer = models.TextField()
    topic = models.CharField(max_length=100)

    source = models.CharField(
        max_length=20,
        choices=[("bible", "Bible"), ("quran", "Quran"), ("both", "Both")],
        default="bible"
    )

    verses_used = models.JSONField(default=list)  # stores verse references

    created_at = models.DateTimeField(auto_now_add=True)