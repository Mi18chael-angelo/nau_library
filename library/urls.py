from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', include('catalogue.urls')),
    path('reservations/', include('reservations.urls')),
    path('reports/', include('reports.urls')),
]