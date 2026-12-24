import random

from faker import Faker

from base_feature_app.management.commands._guards import FakeDataCommand
from base_feature_app.models import User, VolunteerApplication, VolunteerPosition

fake = Faker('es_CO')

POSITIONS = [
    {
        'category': 'photographer',
        'title_es': 'Fotógrafo de Mascotas',
        'title_en': 'Pet Photographer',
        'description_es': 'Captura las mejores fotos de nuestros animales para ayudarlos a encontrar un hogar. Tus imágenes son la primera impresión que los adoptantes tienen.',
        'description_en': 'Capture the best photos of our animals to help them find a home. Your images are the first impression adopters get.',
        'requirements_es': 'Cámara propia (DSLR o mirrorless preferible). Disponibilidad los fines de semana.',
        'requirements_en': 'Own camera (DSLR or mirrorless preferred). Weekend availability.',
        'icon': 'camera',
        'order': 1,
    },
    {
        'category': 'shelter_helper',
        'title_es': 'Ayudante de Refugio',
        'title_en': 'Shelter Helper',
        'description_es': 'Ayuda con la alimentación, limpieza y cuidado diario de los animales en el refugio. Tu presencia hace una gran diferencia.',
        'description_en': 'Help with feeding, cleaning, and daily care of animals at the shelter. Your presence makes a big difference.',
        'requirements_es': 'Amor por los animales. Disponibilidad mínima de 4 horas semanales.',
        'requirements_en': 'Love for animals. Minimum availability of 4 hours per week.',
        'icon': 'heart',
        'order': 2,
    },
    {
        'category': 'driver',
        'title_es': 'Conductor / Transportador',
        'title_en': 'Driver / Transporter',
        'description_es': 'Transporta animales rescatados al refugio o a citas veterinarias. Tu vehículo puede salvar vidas.',
        'description_en': 'Transport rescued animals to the shelter or veterinary appointments. Your vehicle can save lives.',
        'requirements_es': 'Licencia de conducir vigente. Vehículo propio con espacio para transportar animales.',
        'requirements_en': 'Valid driver\'s license. Own vehicle with space to transport animals.',
        'icon': 'truck',
        'order': 3,
    },
    {
        'category': 'veterinary_volunteer',
        'title_es': 'Voluntario Veterinario',
        'title_en': 'Veterinary Volunteer',
        'description_es': 'Presta tus conocimientos veterinarios para cuidar la salud de nuestros animales. Desde chequeos básicos hasta asistencia en cirugías.',
        'description_en': 'Lend your veterinary knowledge to care for our animals\' health. From basic checkups to surgical assistance.',
        'requirements_es': 'Estudiante avanzado o profesional en medicina veterinaria.',
        'requirements_en': 'Advanced student or professional in veterinary medicine.',
        'icon': 'stethoscope',
        'order': 4,
    },
    {
        'category': 'social_media',
        'title_es': 'Community Manager',
        'title_en': 'Social Media Manager',
        'description_es': 'Gestiona nuestras redes sociales para dar visibilidad a los animales en adopción y a las campañas del refugio.',
        'description_en': 'Manage our social media to give visibility to animals up for adoption and shelter campaigns.',
        'requirements_es': 'Experiencia básica en redes sociales. Creatividad y compromiso.',
        'requirements_en': 'Basic social media experience. Creativity and commitment.',
        'icon': 'share2',
        'order': 5,
    },
    {
        'category': 'event_coordinator',
        'title_es': 'Coordinador de Eventos',
        'title_en': 'Event Coordinator',
        'description_es': 'Organiza jornadas de adopción, recaudación de fondos y eventos comunitarios que conectan a la comunidad con nuestra causa.',
        'description_en': 'Organize adoption drives, fundraisers, and community events that connect the community with our cause.',
        'requirements_es': 'Habilidades de organización y comunicación. Experiencia en eventos es un plus.',
        'requirements_en': 'Organizational and communication skills. Event experience is a plus.',
        'icon': 'calendar-check',
        'order': 6,
    },
    {
        'category': 'foster_home',
        'title_es': 'Hogar Temporal',
        'title_en': 'Foster Home',
        'description_es': 'Ofrece tu hogar como refugio temporal para animales que necesitan recuperación o socialización antes de ser adoptados.',
        'description_en': 'Offer your home as a temporary shelter for animals that need recovery or socialization before adoption.',
        'requirements_es': 'Espacio adecuado en tu hogar. Compromiso mínimo de 2 semanas.',
        'requirements_en': 'Adequate space in your home. Minimum commitment of 2 weeks.',
        'icon': 'home',
        'order': 7,
    },
    {
        'category': 'fundraiser',
        'title_es': 'Recaudador de Fondos',
        'title_en': 'Fundraiser',
        'description_es': 'Ayuda a recaudar fondos para cubrir los costos veterinarios, alimentación y operaciones del refugio.',
        'description_en': 'Help raise funds to cover veterinary costs, food, and shelter operations.',
        'requirements_es': 'Habilidades de comunicación y persuasión. Red de contactos es un plus.',
        'requirements_en': 'Communication and persuasion skills. Network of contacts is a plus.',
        'icon': 'hand-coins',
        'order': 8,
    },
    {
        'category': 'educator',
        'title_es': 'Educador / Tallerista',
        'title_en': 'Educator / Workshop Leader',
        'description_es': 'Dicta charlas y talleres sobre tenencia responsable, primeros auxilios para mascotas y bienestar animal en colegios y comunidades.',
        'description_en': 'Lead talks and workshops on responsible pet ownership, pet first aid, and animal welfare in schools and communities.',
        'requirements_es': 'Habilidades de comunicación y pedagogía. Conocimientos en bienestar animal.',
        'requirements_en': 'Communication and teaching skills. Knowledge of animal welfare.',
        'icon': 'graduation-cap',
        'order': 9,
    },
    {
        'category': 'designer',
        'title_es': 'Diseñador Gráfico',
        'title_en': 'Graphic Designer',
        'description_es': 'Crea material visual para campañas, redes sociales y eventos del refugio. Tu creatividad ayuda a darle visibilidad a nuestra causa.',
        'description_en': 'Create visual materials for campaigns, social media, and shelter events. Your creativity helps give visibility to our cause.',
        'requirements_es': 'Manejo de herramientas de diseño (Canva, Figma, Adobe). Portfolio deseable.',
        'requirements_en': 'Proficiency in design tools (Canva, Figma, Adobe). Portfolio desirable.',
        'icon': 'palette',
        'order': 10,
    },
    {
        'category': 'translator',
        'title_es': 'Traductor',
        'title_en': 'Translator',
        'description_es': 'Ayuda a traducir contenido de la plataforma, perfiles de animales y comunicaciones para llegar a más personas.',
        'description_en': 'Help translate platform content, animal profiles, and communications to reach more people.',
        'requirements_es': 'Dominio del español e inglés. Experiencia en traducción es un plus.',
        'requirements_en': 'Fluent in Spanish and English. Translation experience is a plus.',
        'icon': 'languages',
        'order': 11,
    },
    {
        'category': 'dog_walker',
        'title_es': 'Paseador de Perros',
        'title_en': 'Dog Walker',
        'description_es': 'Saca a pasear a los perros del refugio para que hagan ejercicio y socialicen. Los paseos son esenciales para su bienestar.',
        'description_en': 'Walk shelter dogs so they get exercise and socialize. Walks are essential for their well-being.',
        'requirements_es': 'Buena condición física. Experiencia con perros de diferentes tamaños. Disponibilidad entre semana.',
        'requirements_en': 'Good physical condition. Experience with dogs of different sizes. Weekday availability.',
        'icon': 'footprints',
        'order': 12,
    },
]


class Command(FakeDataCommand):
    help = 'Create VolunteerPosition records for Tu Huella'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=12, help='Number of positions to create')
        parser.add_argument('--applications', type=int, default=8,
                            help='Number of VolunteerApplication rows to seed (0 to skip)')

    def handle(self, *args, **options):
        count = min(options['count'], len(POSITIONS))
        created = 0
        for pos_data in POSITIONS[:count]:
            _, was_created = VolunteerPosition.objects.get_or_create(
                category=pos_data['category'],
                defaults=pos_data,
            )
            if was_created:
                created += 1

        self.stdout.write(self.style.SUCCESS(f'Created {created} volunteer positions'))

        # Seed VolunteerApplications linking adopters with positions
        applications_target = options['applications']
        if applications_target <= 0:
            return

        adopters = list(User.objects.filter(role=User.Role.ADOPTER))
        positions = list(VolunteerPosition.objects.filter(is_active=True))
        if not adopters or not positions:
            self.stdout.write(self.style.WARNING(
                'Skipping VolunteerApplications: need adopter users and active positions.'
            ))
            return

        existing_pairs = set(
            VolunteerApplication.objects.values_list('user_id', 'position_id')
        )
        statuses = [
            VolunteerApplication.Status.PENDING,
            VolunteerApplication.Status.PENDING,
            VolunteerApplication.Status.REVIEWED,
            VolunteerApplication.Status.ACCEPTED,
            VolunteerApplication.Status.REJECTED,
        ]

        apps_created = 0
        attempts = 0
        while apps_created < applications_target and attempts < applications_target * 5:
            attempts += 1
            user = random.choice(adopters)
            position = random.choice(positions)
            if (user.pk, position.pk) in existing_pairs:
                continue
            existing_pairs.add((user.pk, position.pk))
            VolunteerApplication.objects.create(
                user=user,
                position=position,
                motivation=fake.paragraph(nb_sentences=2),
                status=random.choice(statuses),
            )
            apps_created += 1

        self.stdout.write(self.style.SUCCESS(f'Created {apps_created} volunteer applications'))
