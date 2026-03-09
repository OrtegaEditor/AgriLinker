from django.db import models
from users.models import User

class Farm(models.Model):
    owner = models.OneToOneField(User, on_delete=models.CASCADE, related_name='farm')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    superficie = models.FloatField(null=True, blank=True)  # en hectares
    latitude = models.FloatField()
    longitude = models.FloatField()
    address = models.TextField()
    photo = models.ImageField(upload_to='farms/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} — {self.owner.username}"