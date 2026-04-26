from django.core.management.base import BaseCommand
import csv
from api.models import Verse   # your model name

class Command(BaseCommand):
    help = "Export scripture data to CSV"

    def handle(self, *args, **kwargs):

        with open("scripture_export.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # header
            writer.writerow(["id", "book", "chapter", "verse", "text", "source", "topic"])

            for row in Verse.objects.all():
                writer.writerow([
                    row.id,
                    row.book,
                    row.chapter,
                    row.verse_number,
                    row.text,
                    row.source,
                    row.topic
                ])

        self.stdout.write(self.style.SUCCESS("Export completed!"))