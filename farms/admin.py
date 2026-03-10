from django.contrib import admin
from leaflet.admin import LeafletGeoAdminMixin
from .models import Farm

@admin.register(Farm)
class FarmAdmin(LeafletGeoAdminMixin, admin.ModelAdmin):
    # Liste des fermes avec les infos principales
    list_display = ('name', 'owner', 'superficie', 'latitude', 'longitude', 'created_at')
    
    # Recherche par nom de ferme ou nom du propriétaire
    search_fields = ('name', 'owner__username', 'address')
    
    # Filtres pour trier les fermes
    list_filter = ('created_at',)

    # Organisation du formulaire pour que ce soit beau
    fieldsets = (
        ('Informations Générales', {
            'fields': ('owner', 'name', 'description', 'photo')
        }),
        ('Données Techniques', {
            'fields': ('superficie', 'address')
        }),
        ('Localisation GPS', {
            'fields': ('latitude', 'longitude'),
            'description': "Coordonnées géographiques de la ferme au Cameroun."
        }),
    )

    # Paramètres de la carte Leaflet pour l'admin
    settings_overrides = {
        'DEFAULT_CENTER': (4.6, 13.5), # Centré sur le Cameroun
        'DEFAULT_ZOOM': 6,
    }