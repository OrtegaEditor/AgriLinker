from django.contrib import admin
from .models import Notification

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    # Colonnes pour une vue d'ensemble rapide
    list_display = ('recipient', 'type', 'title', 'is_read', 'created_at')
    
    # Filtres pour trier par importance ou par date
    list_filter = ('is_read', 'type', 'created_at')
    
    # Recherche par destinataire ou par contenu du message
    search_fields = ('recipient__username', 'title', 'message')
    
    # Action personnalisée pour marquer plusieurs notifications comme lues
    actions = ['mark_as_read']

    @admin.action(description="Marquer les notifications sélectionnées comme lues")
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    
    # Organisation du formulaire
    fieldsets = (
        ('Destinataire et Type', {
            'fields': ('recipient', 'type', 'is_read')
        }),
        ('Contenu du Message', {
            'fields': ('title', 'message')
        }),
        ('Horodatage', {
            'fields': ('created_at',),
        }),
    )
    
    # Empêcher la modification de la date de création
    readonly_fields = ('created_at',)