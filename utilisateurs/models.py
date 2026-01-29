from django.db import models
from django.contrib.auth.models import AbstractUser

class Utilisateur(AbstractUser):
    ROLES = [
        ("admin", "Administrateur"),
        ("medecin", "Médecin"),
        ("secretaire", "Secrétaire"),
        ("pharmacien", "Pharmacien"),
        ("patient", "Patient"),
    ]
    role = models.CharField(max_length=20, choices=ROLES)
    telephone = models.CharField(max_length=20, blank=True)
    adresse = models.CharField(max_length=255, blank=True)
    date_naissance = models.DateField(null=True, blank=True)

    groups = models.ManyToManyField(
        "auth.Group",
        related_name="utilisateur_set",
        blank=True,
        help_text="The groups this user belongs to.",
        verbose_name="groups",
    )
    user_permissions = models.ManyToManyField(
        "auth.Permission",
        related_name="utilisateur_set",
        blank=True,
        help_text="Specific permissions for this user.",
        verbose_name="user permissions",
    )

    def get_age(self):
        """Calculate age from birthdate."""
        if not self.date_naissance:
            return None
        from datetime import date
        today = date.today()
        return today.year - self.date_naissance.year - (
            (today.month, today.day) < (self.date_naissance.month, self.date_naissance.day)
        )

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.get_role_display()})"
