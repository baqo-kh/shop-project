"""
URL configuration for shop_project.

/                       -> პროდუქტების სია
/products/<id>/         -> პროდუქტის დეტალები
/products/create/       -> პროდუქტის დამატება (authenticated)
/products/<id>/update/  -> პროდუქტის რედაქტირება (authenticated)
/products/<id>/delete/  -> პროდუქტის წაშლა (authenticated)
/categories/            -> კატეგორიების სია
/orders/                -> ჩემი შეკვეთები (authenticated)
/orders/create/<pid>/   -> შეკვეთის შექმნა კონკრეტულ პროდუქტზე
/register/, /login/, /logout/, /password-reset/...
/admin/                 -> Django Admin
/api/...                -> DRF REST API
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('shop.api_urls')),
    path('', include('shop.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
