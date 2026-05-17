"""
LifeSync 系统路由配置。
"""
from django.contrib import admin
from django.urls import path, include
from Home import views as home_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view.home, name="home"),
    path('users/', include('users.urls'), name="users"),
    path('doctors/', include('Doctors.urls'), name="Doctors"),
    path('stores/', include('Stores.urls'), name="Stores"),
]
