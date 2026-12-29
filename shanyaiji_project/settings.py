import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# SECRET_KEY：本地开发用兜底密钥；生产环境（Render/PythonAnywhere）务必在
# 控制台环境变量 DJANGO_SECRET_KEY 中注入，不要上传真实密钥到仓库
SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'django-insecure-shanyaiji-dev-key-change-in-production'
)

# ---------------- 运行环境判断 ----------------
# Render 自动注入 RENDER=true；PythonAnywhere 注入 PYTHONANYWHERE_SITE；
# 两者都没有 → 视为本地开发。不再依赖写死的本地/服务器路径。
IS_RENDER = 'RENDER' in os.environ
IS_PYTHONANYWHERE = 'PYTHONANYWHERE_SITE' in os.environ

if IS_RENDER or IS_PYTHONANYWHERE:
    # 生产环境默认关闭 DEBUG；需要临时排查时再在环境变量打开
    DEBUG = os.environ.get('DJANGO_DEBUG', 'False').lower() in ('1', 'true', 'yes')
else:
    DEBUG = True

if IS_RENDER:
    # 免费域名 <服务名>.onrender.com；绑定自定义域名时，在 Render 环境变量
    # DJANGO_ALLOWED_HOSTS 里用逗号分隔追加（如 mydomain.com,www.mydomain.com）
    ALLOWED_HOSTS = [
        h.strip()
        for h in os.environ.get('DJANGO_ALLOWED_HOSTS', '*').split(',')
        if h.strip()
    ]
    CSRF_TRUSTED_ORIGINS = ['https://*.onrender.com']
    # Render 免费版无 Nginx，由 Django 直接提供 /media/ 商品图片（见 urls.py）
    SERVE_MEDIA = True
    # Render 在反向代理后面终止 TLS，此设置让 is_secure()/CSRF 正确识别 https
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
elif IS_PYTHONANYWHERE:
    ALLOWED_HOSTS = ['xiaoxiao.pythonanywhere.com', '127.0.0.1', 'localhost']
    CSRF_TRUSTED_ORIGINS = ['https://xiaoxiao.pythonanywhere.com']
    SERVE_MEDIA = False
else:
    ALLOWED_HOSTS = ['127.0.0.1', 'localhost']
    SERVE_MEDIA = False

INSTALLED_APPS = [
    # 必须放在 django.contrib.admin 之前，否则翻译字段不会在后台显示
    'modeltranslation',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'core',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    # Whitenoise：生产环境（Render）由它提供 collectstatic 后的 /static/ 静态文件
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'shanyaiji_project.urls'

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
                'django.template.context_processors.i18n',
            ],
        },
    },
]

WSGI_APPLICATION = 'shanyaiji_project.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'zh-hans'
TIME_ZONE = 'Asia/Shanghai'
USE_I18N = True
USE_TZ = True

LANGUAGES = [
    ('zh-hans', '简体中文'),
    ('zh-hant', '繁體中文'),
    ('en', 'English'),
    ('ms', 'Bahasa Melayu'),
]

LOCALE_PATHS = [BASE_DIR / 'locale']

# ---------------- Modeltranslation 配置 ----------------
MODELTRANSLATION_DEFAULT_LANGUAGE = 'zh-hans'
MODELTRANSLATION_LANGUAGES = ('zh-hans', 'zh-hant', 'en', 'ms')
# --------------------------------------------------------

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'core' / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'