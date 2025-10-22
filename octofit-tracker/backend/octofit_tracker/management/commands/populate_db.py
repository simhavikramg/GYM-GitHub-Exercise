from django.core.management.base import BaseCommand
from apps.accounts.models import User
from apps.teams.models import Team
from apps.activities.models import Activity
from django.db import transaction

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        with transaction.atomic():
            self.stdout.write(self.style.WARNING('Deleting old data...'))
            User.objects.all().delete()
            Team.objects.all().delete()
            Activity.objects.all().delete()

            self.stdout.write(self.style.SUCCESS('Creating teams...'))
            marvel = Team.objects.create(name='Team Marvel')
            dc = Team.objects.create(name='Team DC')

            self.stdout.write(self.style.SUCCESS('Creating users...'))
            tony = User.objects.create(username='ironman', email='tony@stark.com', team=marvel)
            steve = User.objects.create(username='captainamerica', email='steve@rogers.com', team=marvel)
            bruce = User.objects.create(username='hulk', email='bruce@banner.com', team=marvel)
            clark = User.objects.create(username='superman', email='clark@kent.com', team=dc)
            brucew = User.objects.create(username='batman', email='bruce@wayne.com', team=dc)
            diana = User.objects.create(username='wonderwoman', email='diana@prince.com', team=dc)

            self.stdout.write(self.style.SUCCESS('Creating activities...'))
            Activity.objects.create(user=tony, type='run', duration=30, calories=300)
            Activity.objects.create(user=steve, type='cycle', duration=45, calories=400)
            Activity.objects.create(user=bruce, type='swim', duration=60, calories=500)
            Activity.objects.create(user=clark, type='fly', duration=120, calories=1000)
            Activity.objects.create(user=brucew, type='fight', duration=90, calories=800)
            Activity.objects.create(user=diana, type='train', duration=60, calories=600)

            self.stdout.write(self.style.SUCCESS('Test data populated successfully!'))
