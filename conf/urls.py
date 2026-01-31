
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('user/', include('users.urls')),
    path('admin/', admin.site.urls),
    path('products/', include('products.urls')),
    path('card/', include('card.urls')),
    path('order/', include('order.urls')),
    path('api/', include('social.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)   
