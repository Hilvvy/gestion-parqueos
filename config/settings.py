import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DEBUG = os.getenv("DJANGO_DEBUG", "1") == "1"
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "local-demo-only-change-before-deploying")
if not DEBUG and SECRET_KEY == "local-demo-only-change-before-deploying":
    raise RuntimeError("Configure DJANGO_SECRET_KEY antes de desplegar.")
ALLOWED_HOSTS = os.getenv("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1,testserver").split(",")
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "parking",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "parking.middleware.RequirePasswordChangeMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "parking.permissions.navigation",
            ]
        },
    }
]
WSGI_APPLICATION = "config.wsgi.application"
PARKING_DB_ENGINE = os.getenv("PARKING_DB_ENGINE", "sqlite").lower()
if PARKING_DB_ENGINE == "sqlserver":
    # Microsoft SQL Server mediante mssql-django y el controlador ODBC 18.
    DATABASES = {
        "default": {
            "ENGINE": "mssql",
            "NAME": os.getenv("PARKING_DB_NAME", "gestion_parqueos"),
            "USER": os.getenv("PARKING_DB_USER", "sa"),
            "PASSWORD": os.getenv("PARKING_DB_PASSWORD", ""),
            "HOST": os.getenv("PARKING_DB_HOST", "localhost"),
            "PORT": os.getenv("PARKING_DB_PORT", "1433"),
            "OPTIONS": {
                "driver": os.getenv("PARKING_DB_DRIVER", "ODBC Driver 18 for SQL Server"),
                "extra_params": os.getenv("PARKING_DB_EXTRA_PARAMS", "TrustServerCertificate=yes"),
            },
            "TEST": {"NAME": os.getenv("PARKING_DB_TEST_NAME", "test_gestion_parqueos")},
        }
    }
elif PARKING_DB_ENGINE == "sqlite":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": os.getenv("PARKING_DATABASE_PATH", BASE_DIR / "db.sqlite3"),
            "OPTIONS": {"timeout": 20, "transaction_mode": "IMMEDIATE"},
        }
    }
else:
    raise RuntimeError("PARKING_DB_ENGINE debe ser 'sqlite' o 'sqlserver'.")
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
LANGUAGE_CODE = "es"
TIME_ZONE = "America/Costa_Rica"
USE_I18N = True
USE_TZ = True
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "dashboard"
LOGOUT_REDIRECT_URL = "login"
AUTHENTICATION_BACKENDS = ["parking.authentication.InstitutionalEmailBackend"]
