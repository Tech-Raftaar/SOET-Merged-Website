import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'django-insecure-soet-sanskaram-university-change-in-production'
)

DEBUG = os.environ.get('DJANGO_DEBUG', 'True').lower() in ('true', '1', 'yes')

ALLOWED_HOSTS = [
    h.strip()
    for h in os.environ.get(
        'DJANGO_ALLOWED_HOSTS',
        'localhost,127.0.0.1,.pythonanywhere.com'
    ).split(',')
    if h.strip()
]

INSTALLED_APPS = [
    'unfold',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Local apps
    'apps.core',
    'apps.academics',
    'apps.people',
    'apps.news_events',
    'apps.committees',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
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
                'apps.core.context_processors.site_context',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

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

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

STORAGES = {
    'default': {
        'BACKEND': 'django.core.files.storage.FileSystemStorage',
    },
    'staticfiles': {
        'BACKEND': 'whitenoise.storage.CompressedStaticFilesStorage',
    },
}

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

UNFOLD = {
    'SITE_TITLE': 'SOET Admin | Sanskaram University',
    'SITE_HEADER': 'Sanskaram University — SOET',
    'SITE_SUBHEADER': 'School of Engineering & Technology CMS',
    'SITE_SYMBOL': 'school',
    'SHOW_HISTORY': True,
    'SHOW_VIEW_ON_SITE': True,
    'COLORS': {
        'primary': {
            '50': '239 244 255',
            '100': '219 230 254',
            '200': '191 211 254',
            '300': '147 180 253',
            '400': '96 138 250',
            '500': '30 64 128',
            '600': '11 34 73',
            '700': '9 28 60',
            '800': '7 22 48',
            '900': '5 16 36',
            '950': '3 10 24',
        },
    },
    'SIDEBAR': {
        'show_search': True,
        'show_all_applications': False,
        'navigation': [
            {
                'title': 'Site & Department',
                'separator': True,
                'items': [
                    {'title': 'Site Settings & Logos', 'icon': 'settings', 'link': '/admin/core/sitesettings/'},
                    {'title': 'About, Vision & Messages', 'icon': 'info', 'link': '/admin/core/departmentprofile/'},
                    {'title': 'Laboratories', 'icon': 'science', 'link': '/admin/core/laboratory/'},
                    {'title': 'Achievement Stats', 'icon': 'analytics', 'link': '/admin/core/achievementstat/'},
                    {'title': 'Department Highlights', 'icon': 'star', 'link': '/admin/core/departmenthighlight/'},
                    {'title': 'Collaborators', 'icon': 'handshake', 'link': '/admin/core/collaborator/'},
                    {'title': 'Quick Links', 'icon': 'link', 'link': '/admin/core/quicklink/'},
                ],
            },
            {
                'title': 'Academics',
                'separator': True,
                'items': [
                    {'title': 'Programs (B.Tech / BCA / etc.)', 'icon': 'menu_book', 'link': '/admin/academics/program/'},
                    {'title': 'Branches & Specializations', 'icon': 'account_tree', 'link': '/admin/academics/branch/'},
                    {'title': 'Syllabus, PYQs & Docs', 'icon': 'description', 'link': '/admin/academics/academicdocument/'},
                ],
            },
            {
                'title': 'People',
                'separator': True,
                'items': [
                    {'title': 'Faculty & Leadership', 'icon': 'groups', 'link': '/admin/people/facultymember/'},
                ],
            },
            {
                'title': 'News & Events',
                'separator': True,
                'items': [
                    {'title': 'Official Notices', 'icon': 'campaign', 'link': '/admin/news_events/notice/'},
                    {'title': 'Events & Activities', 'icon': 'event', 'link': '/admin/news_events/event/'},
                ],
            },
            {
                'title': 'Committees & Teams',
                'separator': True,
                'items': [
                    {'title': 'Committees & Tech Raftaar', 'icon': 'gavel', 'link': '/admin/committees/committee/'},
                ],
            },
            {
                'title': 'Users & Access',
                'separator': True,
                'items': [
                    {'title': 'Users', 'icon': 'person', 'link': '/admin/auth/user/'},
                    {'title': 'Groups', 'icon': 'shield', 'link': '/admin/auth/group/'},
                ],
            },
        ],
    },
}
