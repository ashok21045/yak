from django.core.management.base import BaseCommand
from core.models import Table

class Command(BaseCommand):

    help = "Create multiple restaurant tables"

    def add_arguments(self, parser):
        parser.add_argument(
            '-n',
            type=int,
            default=10,
            help='Number of tables to create'
        )

    def handle(self, *args, **options):

        n = options['n']

        for i in range(1, n + 1):
            Table.objects.get_or_create(
                name=f"Table {i}",
                defaults={'capacity': 4}
            )

        self.stdout.write(
            self.style.SUCCESS(f"Successfully created {n} tables")
        )