from django.contrib import admin
from .models import Culture, SeasonalProduction

class SeasonalProductionInline(admin.TabularInline):
    model = SeasonalProduction
    extra = 1  # Affiche une ligne vide pour ajouter un rendement rapidement
    fields = ('season', 'total_production', 'losses', 'sales_made', 'date')

@admin.register(Culture)
class CultureAdmin(admin.ModelAdmin):
    # Colonnes principales pour le catalogue
    list_display = ('name', 'farm', 'category', 'quantity_available', 'unit', 'price_per_unit', 'status', 'is_perishable')
    
    # Filtres pour retrouver les produits rapidement
    list_filter = ('category', 'status', 'is_perishable', 'farm__owner__zone')
    
    # Recherche par nom de culture ou nom de ferme
    search_fields = ('name', 'farm__name', 'description')
    
    # On ajoute les rendements saisonniers à l'intérieur de la page Culture
    inlines = [SeasonalProductionInline]
    
    # Organisation du formulaire
    fieldsets = (
        ('Identification', {
            'fields': ('farm', 'name', 'category', 'photo', 'description')
        }),
        ('Stock et Prix', {
            'fields': ('quantity_available', 'unit', 'price_per_unit', 'status')
        }),
        ('Logistique', {
            'fields': ('available_date', 'is_perishable')
        }),
        ('Dates Système', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at')

@admin.register(SeasonalProduction)
class SeasonalProductionAdmin(admin.ModelAdmin):
    list_display = ('culture', 'season', 'total_production', 'losses', 'net_production_display', 'date')
    list_filter = ('season', 'date')
    
    # Pour afficher la propriété calculée dans la liste
    def net_production_display(self, obj):
        return obj.net_production
    net_production_display.short_description = 'Production Nette'