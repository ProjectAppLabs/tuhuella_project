"""The fake-data commands refuse to run outside development (commands/_guards.py)."""
from io import StringIO

import pytest
from django.core.management import call_command, get_commands
from django.core.management.base import CommandError

from base_feature_app.management.commands import create_fake_data
from base_feature_app.models import User

# Every command of the app, read from Django, so that one added without the guard fails
# here. One that never writes fake data goes in the set, with its reason.
WITHOUT_FAKE_DATA = frozenset()
FAKE_DATA_COMMANDS = sorted(
    name for name, app in get_commands().items()
    if app == 'base_feature_app' and name not in WITHOUT_FAKE_DATA
)


def test_command_list_sees_the_whole_folder():
    """Fails if the list goes blind, which would leave the refusals below without cases."""
    steps = {step[0] for step in create_fake_data.STEPS if step}
    others = {'backfill_shelter_videos', 'create_fake_data', 'delete_fake_data'}

    assert steps | others <= set(FAKE_DATA_COMMANDS)


@pytest.mark.parametrize('environment', ['production', 'staging', ''])
@pytest.mark.parametrize('name', FAKE_DATA_COMMANDS)
def test_command_refuses_outside_development(settings, name, environment):
    """Fails if a command gets as far as the database of a published site.

    Without the django_db mark on purpose: a command that does not refuse never raises this error.
    """
    settings.DJANGO_ENV = environment

    with pytest.raises(CommandError, match='refuses to run'):
        call_command(name)


def test_refusal_names_the_command_the_environment_and_the_database(settings):
    """Fails if whoever ran it cannot tell which database was about to be written."""
    settings.DJANGO_ENV = 'production'

    with pytest.raises(CommandError) as refusal:
        call_command('create_users')

    message = str(refusal.value)
    assert 'create_users' in message
    assert "'production'" in message
    assert repr(str(settings.DATABASES['default']['NAME'])) in message


@pytest.mark.parametrize(('environment', 'options'), [
    ('development', {}),
    ('production', {'allow_production': True}),
    ('staging', {'allow_production': True}),
])
def test_command_goes_ahead_in_development_or_when_told_to(settings, environment, options):
    """Fails if the guard also stops a developer, or a deliberate refresh of staging.

    Without --confirm the teardown stops at its own question, which comes after the guard.
    """
    settings.DJANGO_ENV = environment
    out = StringIO()

    call_command('delete_fake_data', stdout=out, **options)

    assert 'Pass --confirm to proceed' in out.getvalue()


@pytest.mark.django_db
def test_permission_reaches_the_steps_of_the_orchestrator(settings, monkeypatch):
    """Fails if a step does not get the permission: each one refuses on its own."""
    settings.DJANGO_ENV = 'production'
    monkeypatch.setattr(create_fake_data, 'STEPS', [('create_users', ['--count', '2'], 'Users')])

    call_command('create_fake_data', allow_production=True, stdout=StringIO())

    assert User.objects.exists()
