from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MijozViewSet, BuyurtmaViewSet

router = DefaultRouter()
router.register("mijozlar", MijozViewSet)
router.register("buyurtmalar", BuyurtmaViewSet)

urlpatterns = [
    path("api/", include(router.urls)),
]