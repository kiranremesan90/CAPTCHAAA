from django.contrib import admin
from django.urls import include,path

urlpatterns = [
    path('', include('cap2.urls')),
    path('captcha/', include('captcha.urls')), 
    path('admin/', admin.site.urls),
]