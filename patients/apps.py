from django.apps import AppConfig


class PatientsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "patients"
    def ready(self):
        # Import templatetags module to ensure they are registered
        from . import templatetags  # noqa