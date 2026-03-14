from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('abc/', views.URLShortenerView.as_view(), name='create_shortener'),
    path('abc/<str:short_code>/', views.RetrieveShortenerView.as_view(), name='retrieve_url')
]
