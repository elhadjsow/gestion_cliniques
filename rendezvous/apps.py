from django.apps import AppConfig


class RendezvousConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "rendezvous"
    def ready(self):
        # Import templatetags module to ensure they are registered
        from . import templatetags  # noqa