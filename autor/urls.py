from rest_framework.routers import DefaultRouter
from .views import AutorView

router = DefaultRouter()
router.register(r'', AutorView, basename="autor")

urlpatterns = router.urls