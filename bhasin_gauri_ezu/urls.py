"""
URL configuration for bhasin_gauri_ezu project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.views.generic import RedirectView, TemplateView
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('', RedirectView.as_view(
        pattern_name='course_info_section_list_url_pattern',
        permanent=False
    )),

    path(
        'login/',
        LoginView.as_view(template_name='course_info/login.html'),
        name='login_url_pattern',
    ),

    path(
        'logout/',
        LogoutView.as_view(),
        name='logout_url_pattern',
    ),

    path('about/', TemplateView.as_view(
        template_name='course_info/about.html'
    ), name='about_url_pattern'),

    path('admin/', admin.site.urls),

    path('', include('course_info.urls')),
]