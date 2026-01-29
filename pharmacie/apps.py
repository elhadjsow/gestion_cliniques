from django.apps import AppConfig


class PharmacieConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "pharmacie"
    def ready(self):
        # Import templatetags module to ensure they are registered
        from . import templatetags  # noqa