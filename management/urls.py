"""
URL configuration for management project.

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
from django.urls import path
from hospitalinfo.views import home,about,patients_detail,girls_list,boys_list,doctor_filter


urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('patients/<int:patients_id>/', patients_detail, name='patient_detail'),
    path('girls/', girls_list, name='girls_list'),
    path('boys/', boys_list, name='boys_list'),
    path('doctor/<str:doctor_name>/',doctor_filter, name='doctor_filter'),
]
