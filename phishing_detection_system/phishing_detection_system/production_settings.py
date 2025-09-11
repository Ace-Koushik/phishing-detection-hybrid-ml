from .settings import *

# Production-specific settings
DEBUG = False

# Only allow your deployment domain
ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']

# Force HTTPS in production
SECURE_SSL_REDIRECT = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True

# Database for production (if different)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
