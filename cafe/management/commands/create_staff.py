from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = 'Create a staff user with username and password'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='Username for the staff user')
        parser.add_argument('password', type=str, help='Password for the staff user')

    def handle(self, *args, **options):
        username = options['username']
        password = options['password']
        User = get_user_model()
        if User.objects.filter(username=username).exists():
            raise CommandError(f'User "{username}" already exists')
        user = User.objects.create_user(username=username, password=password)
        user.is_staff = True
        user.save()
        self.stdout.write(self.style.SUCCESS(f'Staff user "{username}" created'))
