"""
URL configuration for gestion_clinique project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from gestion_clinique import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('patients/', include('patients.urls')),
    path('rendezvous/', include('rendezvous.urls')),
    path('appointments/', RedirectView.as_view(url='/rendezvous/', permanent=False)),
    path('consultations/', include('consultations.urls')),
    path('factures/', include('factures.urls')),
    path('billing/', RedirectView.as_view(url='/factures/', permanent=False)),
    path('pharmacie/', include('pharmacie.urls')),
    path('pharmacy/', RedirectView.as_view(url='/pharmacie/', permanent=False)),
    path('utilisateurs/', include('utilisateurs.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    # ...routes à compléter pour chaque module métier...
]
