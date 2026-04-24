from django.core.management.base import BaseCommand
from api.models import Verse
import xml.etree.ElementTree as ET

class Command(BaseCommand):
    help = 'Import Quran XML into the database'

    def add_arguments(self, parser):
        parser.add_argument('file_path', type=str, help='Path to the Quran XML file')

    def handle(self, *args, **kwargs):
        file_path = kwargs['file_path']
        source = 'quran'

        tree = ET.parse(file_path)
        root = tree.getroot()

        count = 0

        # Loop through chapters (Surahs)
        for chapter in root.findall('.//Chapter'):
            chapter_number = int(chapter.get('ChapterID'))
            chapter_name = chapter.get('ChapterName')

            # Loop through verses
            for verse in chapter.findall('Verse'):
                verse_number = int(verse.get('VerseID'))
                text = verse.text

                # Clean text (important because of CDATA)
                text = text.strip() if text else ''

                Verse.objects.create(
                    book=chapter_name,   # using Surah name as book
                    chapter=chapter_number,
                    verse_number=verse_number,
                    text=text,
                    source=source
                )

                count += 1

        self.stdout.write(self.style.SUCCESS(f'Successfully imported {count} Quran verses'))