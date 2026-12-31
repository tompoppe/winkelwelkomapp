"""Local development only. Keep the server bound to loopback."""
import os
import secrets
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
data_override = os.environ.get("WINKELWELKOM_DATA_DIR")
SECRET_DIR = Path(data_override) if data_override else Path.home() / ".local/share/winkelwelkom/dev"
project = BASE_DIR.parent
DATABASE_DIR = Path(data_override) if data_override else project.with_name(project.name + "db")
SECRET_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
DATABASE_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
# US-101, US-103, US-111 — Persist the signing secret across restarts. Anonymised identity
# reservations and session checks depend on this key.
key_file = SECRET_DIR / "secret.key"
if not key_file.exists():
    with key_file.open("x") as stream:
        key_file.chmod(0o600)
        stream.write(secrets.token_urlsafe(64))
SECRET_KEY = key_file.read_text().strip()

DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "192.168.0.230"]
"""[::1]"""
# US-101, US-111, US-112 — Use the email-based account model for sign-in and password recovery.
AUTH_USER_MODEL = "accounts.User"
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.Argon2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
]

INSTALLED_APPS = [
    'accounts',
    'volunteers',
    'activities',
    'planning',
    'validation',
    'reporting',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

# US-103, US-105, US-301, US-304, US-306, US-501, US-502 — Begin SQLite write transactions before
# reading the state that authorises a change.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': DATABASE_DIR / 'db.sqlite3',
        # Serialize checks and writes for US-103/105 (last Administrator).
        'OPTIONS': {'transaction_mode': 'IMMEDIATE'},
    }
}


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

# US-101, US-112 — Apply one password policy to registration and recovery.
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


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'nl-be'
LANGUAGES = [('nl-be', 'Nederlands (België)')]
FORMAT_MODULE_PATH = 'config.formats'

# US-303, US-401, US-504, US-601, US-603, US-604 — The local start date determines the working
# day and report period, even when the UTC date differs.
TIME_ZONE = 'Europe/Brussels'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# US-112 — Offline by default. Both environment variables opt this process into Gmail.
EMAIL_FILE_PATH = SECRET_DIR / "outbox"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_TIMEOUT = 15
EMAIL_HOST_USER = os.environ.get("WINKELWELKOM_GMAIL_ADDRESS", "").strip()
EMAIL_HOST_PASSWORD = os.environ.get("WINKELWELKOM_GMAIL_APP_PASSWORD", "").replace(" ", "")
if EMAIL_HOST_USER and EMAIL_HOST_PASSWORD:
    EMAIL_BACKEND = "config.mail.GmailBackend"
    DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
else:
    EMAIL_BACKEND = "config.mail.LocalOutbox"
    DEFAULT_FROM_EMAIL = "winkelwelkom@example.invalid"
