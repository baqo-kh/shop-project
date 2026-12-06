from rest_framework.routers import DefaultRouter

from .api_views import CategoryViewSet, ProductViewSet

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='api-product')
router.register(r'categories', CategoryViewSet, basename='api-category')

urlpatterns = router.urls
