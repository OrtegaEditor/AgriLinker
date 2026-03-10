from django.contrib import admin
from .models import Reservation

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    # Colonnes affichées dans la liste
    list_display = ('id', 'buyer', 'culture', 'quantity', 'total_price', 'status', 'created_at')
    
    # Filtres sur le côté pour gérer les commandes rapidement
    list_filter = ('status', 'delivery_requested', 'created_at')
    
    # Barre de recherche (recherche par nom d'acheteur ou nom de culture)
    search_fields = ('buyer__username', 'culture__name')
    
    # Rendre le champ total_price "lecture seule" car il est calculé automatiquement
    readonly_fields = ('total_price', 'created_at', 'updated_at')
    
    # Organisation des champs dans le formulaire d'édition
    fieldsets = (
        ('Informations de Base', {
            'fields': ('buyer', 'culture', 'status')
        }),
        ('Détails Commande', {
            'fields': ('quantity', 'total_price')
        }),
        ('Livraison et Rendez-vous', {
            'fields': ('delivery_requested', 'delivery_deadline', 'appointment_date', 'notes')
        }),
        ('Dates Système', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',) # Cette section sera masquée par défaut
        }),
    )