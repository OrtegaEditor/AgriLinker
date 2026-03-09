from django.db import models
from users.models import User
from cultures.models import Culture

class Reservation(models.Model):
    STATUS = [
        ('pending', 'En attente'),
        ('confirmed', 'Confirmée'),
        ('cancelled', 'Annulée'),
        ('delivered', 'Livrée'),
    ]

    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations')
    culture = models.ForeignKey(Culture, on_delete=models.CASCADE, related_name='reservations')
    quantity = models.FloatField()
    total_price = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=15, choices=STATUS, default='pending')
    delivery_requested = models.BooleanField(default=False)
    delivery_deadline = models.DateTimeField(null=True, blank=True)
    appointment_date = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        # Calcul automatique du prix
        self.total_price = self.quantity * self.culture.price_per_unit
        super().save(*args, **kwargs)