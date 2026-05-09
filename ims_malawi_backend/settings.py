# ims_malawi_backend/settings.py
import os
from pathlib import Path
from dotenv import load_dotenv
from datetime import timedelta
import django.conf.locale

# Load environment variables
load_dotenv()

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-your-secret-key-here-change-in-production')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv('DEBUG', 'True') == 'True'

ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

# Application definition
INSTALLED_APPS = [
    # Jazzmin - Admin Theme (must be before django.contrib.admin)
    'jazzmin',
    
    # Django Apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Third Party Apps
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    'drf_yasg',
    'django_filters',
    
    # Custom Apps
    'core.apps.CoreConfig',
    'content.apps.ContentConfig',
    'payments.apps.PaymentsConfig',
    'subscriptions.apps.SubscriptionsConfig',
    'comments.apps.CommentsConfig',
    'analytics.apps.AnalyticsConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',  # IMPORTANT: For language support
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'ims_malawi_backend.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'ims_malawi_backend.wsgi.application'

# Database Configuration - Using SQLite for development
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# ==============================================
# INTERNATIONALIZATION & LANGUAGE SETTINGS
# THIS IS THE FIX FOR CHICHEWA LANGUAGE
# ==============================================

# Default language
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Blantyre'
USE_I18N = True
USE_TZ = True

# Register custom language code for Chichewa
# This tells Django to recognize 'ny' as a valid language
EXTRA_LANG_INFO = {
    'ny': {
        'bidi': False,           # Chichewa is not right-to-left
        'code': 'ny',
        'name': 'Chichewa',
        'name_local': 'Chichewa',
    },
}

# Merge custom language info with Django's internal language database
django.conf.locale.LANG_INFO.update(EXTRA_LANG_INFO)

# Define supported languages for the website
LANGUAGES = [
    ('en', 'English'),
    ('ny', 'Chichewa'),
]

# Where translation files will be stored
LOCALE_PATHS = [
    os.path.join(BASE_DIR, 'locale'),
]

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_DIRS = [
    BASE_DIR / "static",
]

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# REST Framework Configuration
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
}

# JWT Configuration
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(hours=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
}

# CORS Configuration
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

CORS_ALLOW_CREDENTIALS = True

# ==============================================
# JAZZMIN CONFIGURATION (Admin Panel Theme)
# ==============================================
JAZZMIN_SETTINGS = {
    "site_title": "IMS Malawi Union Admin",
    "site_header": "IMS Malawi Union",
    "site_brand": None,  # Set to None to hide
    "site_logo": None,
    "login_logo": None,
    "site_icon": "/media/logos/ims-icon.png",
    "custom_css": "static/admin/css/custom.css",  
    
    "site_logo_classes": "",
    "welcome_sign": "Welcome to IMS Malawi Union Admin Panel",
    "copyright": "IMS Malawi Union",
    "search_model": ["auth.User", "content.ContentItem"],
    "topmenu_links": [
        {"name": "Home", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"name": "View Site", "url": "/", "new_window": True},
    ],
    "show_ui_builder": True,
    "language_chooser": True,
    "show_sidebar": True,
    "navigation_expanded": True,
    "hide_apps": [],
    "hide_models": [],
    "order_with_respect_to": ["auth", "content", "core", "payments"],
    "custom_links": {},
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user",
        "auth.Group": "fas fa-users",
        "content.ContentItem": "fas fa-photo-video",
        "content.Event": "fas fa-calendar-alt",
        "content.Gallery": "fas fa-images",
        "content.Ministry": "fas fa-church",
        "subscriptions.Subscriber": "fas fa-envelope",
        "comments.Comment": "fas fa-comments",
        "analytics.ActivityLog": "fas fa-chart-line",
        "payments.Donation": "fas fa-hand-holding-usd",
        "core.ChurchLeadership": "fas fa-user-tie",
        "core.PrayerRequest": "fas fa-pray",
    },
    "default_icon_parents": "fas fa-chevron-circle-right",
    "default_icon_children": "fas fa-circle",
    "related_modal_active": False,
    "custom_css": None,
    "custom_js": None,
    "use_google_fonts_cdn": True,
    "show_ui_builder": False,
    "changeform_format": "horizontal_tabs",
    "changeform_format_overrides": {"auth.user": "collapsible", "auth.group": "vertical_tabs"},
    "language_chooser": True,
}

# ==============================================
# AUTHENTICATION & LOGIN/REDIRECT SETTINGS
# ==============================================

LOGIN_URL = '/admin/login/'
LOGIN_REDIRECT_URL = '/admin/'
LOGOUT_URL = '/admin/logout/'
LOGOUT_REDIRECT_URL = '/admin/login/'

# ==============================================
# LOGGING CONFIGURATION
# ==============================================

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {asctime} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': os.path.join(BASE_DIR, 'logs', 'debug.log'),
            'formatter': 'verbose',
        },
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file', 'console'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}

# Ensure logs directory exists
os.makedirs(os.path.join(BASE_DIR, 'logs'), exist_ok=True)

# Add this at the VERY END of settings.py
from django import template
from django.template import defaultfilters

# Monkey patch to restore the deprecated length_is filter
@defaultfilters.register.filter(name='length_is')
def length_is(value, arg):
    """Restore the deprecated length_is filter"""
    try:
        return len(value) == int(arg)
    except (ValueError, TypeError):
        return False

# Also register it directly
if not hasattr(defaultfilters, 'length_is'):
    defaultfilters.length_is = length_is