from django.db import models
from users.models import User

class Notification(models.Model):
    TYPES = [
        ('new_product', 'Nouveau produit dans ta zone'),
        ('reservation', 'Réservation reçue'),
        ('status_change', 'Changement de statut'),
        ('appointment', 'Rendez-vous'),
    ]

    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    type = models.CharField(max_length=20, choices=TYPES)
    title = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)    