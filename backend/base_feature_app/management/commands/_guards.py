"""Fake data belongs to development: its commands refuse to run anywhere else.

Staging is a published site too, so it refuses as well. To refresh it on purpose,
the caller says so in the command line with ``--allow-production``.
"""
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError


class FakeDataCommand(BaseCommand):
    """Base of every command that creates, replaces or deletes fake data.

    The check sits in ``execute``, before ``handle`` touches the database, so it covers
    the console and ``call_command`` alike. ``DJANGO_ENV`` decides, and not ``DEBUG``:
    ``manage.py`` loads the development settings on a server too.
    """

    def create_parser(self, prog_name, subcommand, **kwargs):
        parser = super().create_parser(prog_name, subcommand, **kwargs)
        parser.add_argument(
            '--allow-production', action='store_true',
            help='Run even though DJANGO_ENV is not development. Only to refresh staging on purpose.',
        )
        return parser

    def execute(self, *args, **options):
        if settings.DJANGO_ENV != 'development' and not options.get('allow_production'):
            raise CommandError(
                f'{self.__module__.rpartition(".")[2]} refuses to run: DJANGO_ENV is '
                f'{settings.DJANGO_ENV!r}, not development, and the database is '
                f'{str(settings.DATABASES["default"]["NAME"])!r}. Point both at a development '
                f'copy, or pass --allow-production to act on this one on purpose.'
            )
        return super().execute(*args, **options)
