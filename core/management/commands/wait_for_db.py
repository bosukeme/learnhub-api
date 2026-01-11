import time
from django.db import connections
from django.db.utils import OperationalError
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Waits for database to be available"

    def handle(self, *args, **options):
        self.stdout.write("Waiting for database...")
        while True:
            try:
                conn = connections["default"]
                conn.cursor()
                break
            except OperationalError:
                time.sleep(1)
        self.stdout.write(self.style.SUCCESS("Database available"))
