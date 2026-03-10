from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    # Les champs qui s'affichent dans la liste des utilisateurs
    list_display = ('username', 'email', 'role', 'phone', 'zone', 'is_verified', 'is_staff')
    
    # Ajout de filtres sur le côté droit
    list_filter = ('role', 'is_verified', 'is_staff', 'is_superuser')
    
    # Pour que tes nouveaux champs soient modifiables dans l'admin
    fieldsets = UserAdmin.fieldsets + (
        ('Informations AgriLinker', {
            'fields': ('role', 'phone', 'photo', 'is_verified')
        }),
        ('Localisation', {
            'fields': ('latitude', 'longitude', 'address', 'zone')
        }),
    )

    # Pour le formulaire de création d'un utilisateur
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations AgriLinker', {
            'fields': ('role', 'phone', 'is_verified')
        }),
    )

admin.site.register(User, CustomUserAdmin)