import os

from django.apps import AppConfig
from django.core.exceptions import ValidationError


class PagesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "pages"

    def ready(self):
        from django.db.models.signals import post_migrate

        post_migrate.connect(ensure_editor, sender=self)


def ensure_editor(sender, **kwargs):
    password = os.environ.get("EDITOR_PASSWORD", "")
    if not password:
        return
    from django.contrib.auth import get_user_model
    from django.contrib.auth.password_validation import validate_password
    from django.db.utils import OperationalError, ProgrammingError

    try:
        validate_password(password)
    except ValidationError as exc:
        raise RuntimeError("EDITOR_PASSWORD was rejected. " + " ".join(exc.messages)) from exc
    username = os.environ.get("EDITOR_USERNAME", "editor")
    User = get_user_model()
    try:
        user, _created = User.objects.get_or_create(username=username, defaults={"is_staff": True})
    except (OperationalError, ProgrammingError):
        return
    user.is_staff = True
    user.set_password(password)
    user.save()
