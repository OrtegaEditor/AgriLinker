from django.db import models
from farms.models import Farm

class ProductCategory(models.TextChoices):
    CEREAL = 'cereal', 'Céréale'
    LEGUME = 'legume', 'Légume/Maraîcher'
    TUBERCULE = 'tubercule', 'Tubercule'
    FRUIT = 'fruit', 'Fruit/Arboriculture'
    INDUSTRIAL = 'industrial', 'Culture industrielle'
    MEDICINAL = 'medicinal', 'Plante médicinale'

class UnitType(models.TextChoices):
    KG = 'kg', 'Kilogramme'
    UNIT = 'unit', 'Unité'
    BUCKET = 'bucket', 'Sceau/Cuvette'
    BUNCH = 'bunch', 'Régime'
    TAS = 'tas', 'Tas'

class Culture(models.Model):
    STATUS = [
        ('available', 'Disponible'),
        ('maturing', 'En maturation'),
        ('exhausted', 'Épuisé'),
    ]

    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='cultures')
    name = models.CharField(max_length=100)           # ex: Maïs, Tomate
    category = models.CharField(max_length=20, choices=ProductCategory.choices)
    unit = models.CharField(max_length=10, choices=UnitType.choices, default='kg')
    quantity_available = models.FloatField(default=0)
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=15, choices=STATUS, default='available')
    photo = models.ImageField(upload_to='cultures/', blank=True, null=True)
    available_date = models.DateField(null=True, blank=True)
    is_perishable = models.BooleanField(default=False)  # délai livraison 48h
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} — {self.farm.name}"


class SeasonalProduction(models.Model):
    """Rendement saisonnier"""
    culture = models.ForeignKey(Culture, on_delete=models.CASCADE, related_name='productions')
    season = models.CharField(max_length=50)   # ex: "Saison A 2024"
    total_production = models.FloatField()
    losses = models.FloatField(default=0)
    sales_made = models.FloatField(default=0)
    notes = models.TextField(blank=True)
    date = models.DateField()

    @property
    def net_production(self):
        return self.total_production - self.losses