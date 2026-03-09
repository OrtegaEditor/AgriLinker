from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Modèle utilisateur personnalisé pour AgriLinker.
    Étend AbstractUser (garde username, password, email, etc.)
    et ajoute les champs spécifiques au projet.
    """

    ROLES = [
        ('farmer', 'Agriculteur'),
        ('buyer', 'Acheteur'),
        ('admin', 'Administrateur'),
    ]

    # Rôle de l'utilisateur
    role = models.CharField(
        max_length=10,
        choices=ROLES,
        default='buyer',
        verbose_name='Rôle'
    )

    # Contact
    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name='Téléphone'
    )

    # Photo de profil
    photo = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True,
        verbose_name='Photo de profil'
    )

    # Localisation GPS
    latitude = models.FloatField(
        null=True,
        blank=True,
        verbose_name='Latitude'
    )
    longitude = models.FloatField(
        null=True,
        blank=True,
        verbose_name='Longitude'
    )
    address = models.TextField(
        blank=True,
        verbose_name='Adresse'
    )
    zone = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Zone / Ville'
    )

    # Statut de vérification
    is_verified = models.BooleanField(
        default=False,
        verbose_name='Compte vérifié'
    )

    # Horodatage (created_at existe déjà via date_joined dans AbstractUser)

    class Meta:
        verbose_name = 'Utilisateur'
        verbose_name_plural = 'Utilisateurs'

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"

    @property
    def is_farmer(self):
        return self.role == 'farmer'

    @property
    def is_buyer(self):
        return self.role == 'buyer'