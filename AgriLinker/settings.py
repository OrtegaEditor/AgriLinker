"""
Django settings for AgriLinker project.
"""

from pathlib import Path
from datetime import timedelta
import os


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# ─────────────────────────────────────────────────────────────────────────────
# SÉCURITÉ
# ─────────────────────────────────────────────────────────────────────────────

# ⚠ IMPORTANT : mettre cette clé dans un fichier .env avant la mise en prod !
SECRET_KEY = 'django-insecure-gvvo&t!@kvc$hh9k$h70c-hij+y68zl2x1l@ul8qvr^(hqchh0'

DEBUG = True  # Passer à False en production

ALLOWED_HOSTS = []  # En prod : ['ton-domaine.com', 'www.ton-domaine.com']


# ─────────────────────────────────────────────────────────────────────────────
# APPLICATIONS INSTALLÉES
# ─────────────────────────────────────────────────────────────────────────────

INSTALLED_APPS = [
    # Django core
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Packages tiers
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    'django_filters',
    'leaflet',

    # Apps AgriLinker
    'users',
    'farms',
    # 'products',
    'reservations',
    # 'core',
    'notifications',
    'cultures',
]

# Modèle utilisateur personnalisé (OBLIGATOIRE pour que users.User fonctionne)
AUTH_USER_MODEL = 'users.User'


# ─────────────────────────────────────────────────────────────────────────────
# MIDDLEWARE  (ordre important : CorsMiddleware doit être EN PREMIER)
# ─────────────────────────────────────────────────────────────────────────────

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',          # ← EN PREMIER, avant tout
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
# ⚠ CORRECTION : tu avais 'django.middleware.common.CommonMiddleware' en DOUBLE
# et CorsMiddleware n'était pas en première position → corrigé ci-dessus.


# ─────────────────────────────────────────────────────────────────────────────
# CORS (autorise le frontend React / application mobile à appeler l'API)
# ─────────────────────────────────────────────────────────────────────────────

CORS_ALLOW_ALL_ORIGINS = True  # ⚠ Dev uniquement !
# En production, remplacer par :
# CORS_ALLOWED_ORIGINS = [
#     'https://ton-domaine.com',
#     'http://localhost:3000',   # React dev
# ]


# ─────────────────────────────────────────────────────────────────────────────
# DJANGO REST FRAMEWORK + JWT
# ─────────────────────────────────────────────────────────────────────────────

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_FILTER_BACKENDS': (
        'django_filters.rest_framework.DjangoFilterBackend',
    ),
    # Pagination globale (optionnel mais recommandé)
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),   
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),   
    'ROTATE_REFRESH_TOKENS': True,                 
    'BLACKLIST_AFTER_ROTATION': False,
    'AUTH_HEADER_TYPES': ('Bearer',),
}


# ─────────────────────────────────────────────────────────────────────────────
# BASE DE DONNÉES
# ─────────────────────────────────────────────────────────────────────────────

# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.sqlite3',
#         'NAME': BASE_DIR / 'db.sqlite3',
#     }
# }

DATABASES = {
    'default': {
        'ENGINE': 'django.contrib.gis.db.backends.postgis',
        'NAME': 'agrilinker_db',
        'USER': 'postgres',
        'PASSWORD': '1234567890',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}


# ─────────────────────────────────────────────────────────────────────────────
# URLS & WSGI
# ─────────────────────────────────────────────────────────────────────────────

ROOT_URLCONF = 'AgriLinker.urls'
WSGI_APPLICATION = 'AgriLinker.wsgi.application'


# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATES
# ─────────────────────────────────────────────────────────────────────────────

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # ⚠ CORRECTION : dossier templates ajouté
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',    # ajouté
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# ─────────────────────────────────────────────────────────────────────────────
# FICHIERS STATIQUES ET MÉDIAS
# ─────────────────────────────────────────────────────────────────────────────

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'   # ⚠ CORRECTION : nécessaire pour collectstatic

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'


# ─────────────────────────────────────────────────────────────────────────────
# VALIDATION DES MOTS DE PASSE
# ─────────────────────────────────────────────────────────────────────────────

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# ─────────────────────────────────────────────────────────────────────────────
# INTERNATIONALISATION
# ─────────────────────────────────────────────────────────────────────────────

LANGUAGE_CODE = 'fr-fr'       # ⚠ CORRECTION : projet en français → fr-fr
TIME_ZONE = 'Africa/Douala'   # ⚠ CORRECTION : fuseau horaire Cameroun
USE_I18N = True
USE_TZ = True


# ─────────────────────────────────────────────────────────────────────────────
# CARTE LEAFLET (OpenStreetMap — centré sur le Cameroun)
# ─────────────────────────────────────────────────────────────────────────────

LEAFLET_CONFIG = {
    'DEFAULT_CENTER': (4.6, 13.5),
    'DEFAULT_ZOOM': 6,
    'MIN_ZOOM': 3,
    'MAX_ZOOM': 18,
    'SCALE': 'both',
}


# ─────────────────────────────────────────────────────────────────────────────
# DIVERS
# ─────────────────────────────────────────────────────────────────────────────

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'  # ⚠ CORRECTION : évite les warnings Django



if os.name == 'nt':
    OSGEO4W_ROOT = r'C:\Users\dell\AppData\Local\Programs\OSGeo4W'
    bin_path = os.path.join(OSGEO4W_ROOT, 'bin')
    
    os.environ['PYTHONUTF8'] = "1"
    os.environ['PGCLIENTENCODING'] = "utf-8"
    
    if os.path.exists(bin_path):
        os.add_dll_directory(bin_path)
    
    os.environ['PATH'] = bin_path + os.path.pathsep + os.environ['PATH']
    
    # Vérifiez bien que c'est gdal312.dll et pas 311 ou 310 dans votre dossier !
    GDAL_LIBRARY_PATH = os.path.join(bin_path, 'gdal312.dll')
    GEOS_LIBRARY_PATH = os.path.join(bin_path, 'geos_c.dll')



# Lancer le serveur  de postgresql : pg_ctl.exe start -D "C:\pgsql\data"
# Logiciel qui permet a postgresql de communiquer avec django :pip install psycopg2

