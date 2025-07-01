from django.core.management.base import BaseCommand
from faker import Faker
from accounts.models import User, UserProfile


class Command(BaseCommand):
    help = 'Crate fake users and profiles'
    def __init__(self, *args, **kwargs):
        super(Command, self).__init__(*args, **kwargs)
        self.fake = Faker()

    def handle(self, *args, **kwargs):
        user = User.objects.create_user(email = self.fake.email(), password = self.fake.password())
        profile = UserProfile.objects.get(user=user)
        profile.first_name = self.fake.first_name()
        profile.last_name = self.fake.last_name()
        profile.phone_number = self.fake.phone_number()
        profile.gender = 'MAN'
        profile.save()


