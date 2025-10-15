from django.core.management.base import BaseCommand
from cafe.models import Review


class Command(BaseCommand):
    help = 'Approve all existing reviews (set approved=True)'

    def handle(self, *args, **options):
        updated = Review.objects.filter(approved=False).update(approved=True)
        self.stdout.write(self.style.SUCCESS(f'Approved {updated} reviews'))
