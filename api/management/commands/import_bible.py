from django.core.management.base import BaseCommand
from api.models import Verse
import xml.etree.ElementTree as ET

class Command(BaseCommand):
    help = 'Import Bible XML into the database'

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str, help='Path to the Bible XML file')

    def handle(self, *args, **kwargs):
        file_path = kwargs['file_path']
        source = 'bible'

        tree = ET.parse(file_path)
        root = tree.getroot()

        count = 0

        # Loop through books
        for book in root.findall('.//BIBLEBOOK'):
            book_name = book.get('bname')

            # Loop through chapters
            for chapter in book.findall('CHAPTER'):
                chapter_number = int(chapter.get('cnumber'))

                # Loop through verses
                for verse in chapter.findall('VERS'):
                    verse_number = int(verse.get('vnumber'))
                    text = verse.text

                    Verse.objects.create(
                        book=book_name,
                        chapter=chapter_number,
                        verse_number=verse_number,
                        text=text,
                        source=source
                    )

                    count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully imported {count} Bible verses'))