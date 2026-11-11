import os

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Create or update the staff editor account from EDITOR_PASSWORD."

    def handle(self, *args, **options):
        password = os.environ.get("EDITOR_PASSWORD", "")
        username = os.environ.get("EDITOR_USERNAME", "editor")
        if not password:
            raise CommandError("Set EDITOR_PASSWORD in the environment. It is not stored in the repository.")
        try:
            validate_password(password)
        except ValidationError as exc:
            raise CommandError(" ".join(exc.messages))
        User = get_user_model()
        user, _created = User.objects.get_or_create(username=username, defaults={"is_staff": True})
        user.is_staff = True
        user.set_password(password)
        user.save()
        self.stdout.write(f"Editor account '{username}' is ready.")
