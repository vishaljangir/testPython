from django.core.management.base import BaseCommand
from users.models import User


class Command(BaseCommand):
    help = 'Seed the database with initial user data'

    def handle(self, *args, **kwargs):
        # Create some sample users
        users = [
            User(name='Alice'),
            User(name='Bob'),
            User(name='Charlie'),
        ]

        # Bulk create users in the database
        User.objects.bulk_create(users)

        self.stdout.write(self.style.SUCCESS('Successfully seeded the database with user data.'))