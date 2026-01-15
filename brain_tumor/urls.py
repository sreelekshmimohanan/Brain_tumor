"""brain_tumor URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.urls import path, re_path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.first),
    path('index/',views.index),
    path('register/addreg',views.addreg),
    path('register/',views.register),
    path('login/addlogin',views.addlogin),
    path('addreg/',views.addreg, name='addreg'),
    path('login/',views.login),
    path('addlogin/',views.addlogin, name='addlogin'),

    path('v_users/',views.v_users),

    path('profile/',views.profile, name='profile'),

    path('upload/',views.upload, name='upload'),
    path('addupload/',views.addupload, name='addupload'),
    path('view_predictions/',views.view_predictions, name='view_predictions'),
    path('add_patients/',views.add_patients, name='add_patients'),
    path('addpatient/',views.addpatient, name='addpatient'),
    path('view_patients/',views.view_patients, name='view_patients'),
    path('add_multiple_uploads/',views.add_multiple_uploads, name='add_multiple_uploads'),

    path('logout/',views.logout),
    path('admin/', admin.site.urls),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
