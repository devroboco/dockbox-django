from pathlib import Path
import environ

# Diretórios base
BASE_DIR = Path(__file__).resolve().parent.parent  # pasta onde está manage.py

# ───────────────────────────────────────────────────────────────────────────────
# Variáveis de ambiente (.env)
# ───────────────────────────────────────────────────────────────────────────────
# Definições com defaults seguros para DEV; em PROD, sobrepor via .env
env = environ.Env(
    DEBUG=(bool, True),
    SECRET_KEY=(str, 'dev-only-change-me'),
    ALLOWED_HOSTS=(list, []),                   # ex: "localhost,127.0.0.1"
    CSRF_TRUSTED_ORIGINS=(list, []),            # ex: "http://localhost,http://127.0.0.1"
    TIME_ZONE=(str, 'America/Araguaina'),
    MAX_UPLOAD_MB=(int, 10),
    DATABASE_URL=(str, f"sqlite:///{BASE_DIR / 'db.sqlite3'}"),
)

# Lê .env da raiz do projeto (ao lado do manage.py), se existir
ENV_FILE = BASE_DIR / '.env'
if ENV_FILE.exists():
    env.read_env(str(ENV_FILE))

# Flags principais
DEBUG = env('DEBUG')
SECRET_KEY = env('SECRET_KEY')
ALLOWED_HOSTS = env('ALLOWED_HOSTS')
CSRF_TRUSTED_ORIGINS = env('CSRF_TRUSTED_ORIGINS')
TIME_ZONE = env('TIME_ZONE')
MAX_UPLOAD_MB = env('MAX_UPLOAD_MB')

# ───────────────────────────────────────────────────────────────────────────────
# Aplicações
# ───────────────────────────────────────────────────────────────────────────────
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'uploads',
]

# ───────────────────────────────────────────────────────────────────────────────
# Middleware
# ───────────────────────────────────────────────────────────────────────────────
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'docbox.urls'

# ───────────────────────────────────────────────────────────────────────────────
# Templates
# ───────────────────────────────────────────────────────────────────────────────
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # você pode usar uma pasta "templates" na raiz; os templates do app também são descobertos via APP_DIRS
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

WSGI_APPLICATION = 'docbox.wsgi.application'

# ───────────────────────────────────────────────────────────────────────────────
# Banco de dados
# ───────────────────────────────────────────────────────────────────────────────
# Em DEV: SQLite (default). Em containers/PROD: definir DATABASE_URL (Postgres).
DATABASES = {
    'default': env.db()
}

# ───────────────────────────────────────────────────────────────────────────────
# Internacionalização
# ───────────────────────────────────────────────────────────────────────────────
LANGUAGE_CODE = 'pt-br'
USE_I18N = True
USE_TZ = True

# ───────────────────────────────────────────────────────────────────────────────
# Arquivos estáticos e de mídia
# ───────────────────────────────────────────────────────────────────────────────
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'   # usado por collectstatic em PROD

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'          # onde os uploads serão salvos (vira volume no Docker)

# Limites de upload (validação na app)
DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024  # 10MB em memória (ajuste se quiser)
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ───────────────────────────────────────────────────────────────────────────────
# Segurança básica (boas práticas)
# ───────────────────────────────────────────────────────────────────────────────
SECURE_CONTENT_TYPE_NOSNIFF = True
# Se fizer TLS atrás do Nginx futuramente, você pode habilitar esta linha:
# SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
