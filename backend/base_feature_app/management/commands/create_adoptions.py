import random

from django.utils import timezone
from faker import Faker

from base_feature_app.management.commands._guards import FakeDataCommand
from base_feature_app.models import AdoptionApplication, Animal, AnimalStatusHistory, User

fake = Faker()


class Command(FakeDataCommand):
    help = 'Create AdoptionApplication records for Mi Huella'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=8)

    def handle(self, *args, **options):
        count = options['count']
        adopters = list(User.objects.filter(role=User.Role.ADOPTER))
        animals = list(
            Animal.objects.filter(status=Animal.Status.PUBLISHED)
            .select_related('shelter__owner')
        )

        if not adopters or not animals:
            self.stdout.write(self.style.WARNING('Need adopter users and published animals.'))
            return

        # Pre-load existing pairs to avoid unique constraint violations
        existing = set(
            AdoptionApplication.objects.values_list('user_id', 'animal_id')
        )

        created = 0
        seen = set(existing)
        for _ in range(count):
            user = random.choice(adopters)
            animal = random.choice(animals)
            key = (user.pk, animal.pk)
            if key in seen:
                continue
            seen.add(key)

            status = random.choice([
                AdoptionApplication.Status.SUBMITTED,
                AdoptionApplication.Status.SUBMITTED,
                AdoptionApplication.Status.REVIEWING,
                AdoptionApplication.Status.INTERVIEW,
                AdoptionApplication.Status.INTERVIEW,
                AdoptionApplication.Status.INTERVIEW,
                AdoptionApplication.Status.APPROVED,
                AdoptionApplication.Status.REJECTED,
            ])
            reviewed_statuses = {
                AdoptionApplication.Status.APPROVED,
                AdoptionApplication.Status.REJECTED,
            }
            application = AdoptionApplication(
                user=user,
                animal=animal,
                status=status,
                form_answers={
                    'has_pets': random.choice([True, False]),
                    'housing_type': random.choice(['house', 'apartment']),
                    'experience': fake.sentence(),
                    'motivation': fake.paragraph(nb_sentences=2),
                },
                notes=fake.sentence() if random.random() < 0.3 else '',
                reviewed_at=timezone.now() if status in reviewed_statuses else None,
            )
            if status == AdoptionApplication.Status.INTERVIEW:
                application.schedule_follow_up()
            application.save()

            # Leave an audit trail when the application was approved
            if status == AdoptionApplication.Status.APPROVED:
                AnimalStatusHistory.objects.create(
                    animal=animal,
                    previous_status=animal.status,
                    new_status=Animal.Status.ADOPTED,
                    reason='Adoption application approved (seed data).',
                    changed_by=animal.shelter.owner,
                )

            created += 1

        self.stdout.write(self.style.SUCCESS(f'Created {created} adoption applications'))
