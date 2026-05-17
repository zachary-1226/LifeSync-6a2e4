"""
LifeSync 系统的 WSGI 配置。
"""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'LifeSync.settings')
application = get_wsgi_application()

