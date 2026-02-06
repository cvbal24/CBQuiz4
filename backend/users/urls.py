from django.urls import path
from . import views
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
path ('admin/', admin.site.urls),
path ('', views.getRoutes, name="routes"),
path ('users/', views.getUsers, name="users"),
]