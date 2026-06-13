from django.urls import  path, include
from rest_framework.routers import DefaultRouter

from .views import ConstructionCompanyViewSet, BuildingViewSet, CommentViewSet

router = DefaultRouter()
router.register('companies', ConstructionCompanyViewSet)
router.register('buildings', BuildingViewSet)
router.register('comments', CommentViewSet)

urlpatterns = [
    path('', include(router.urls))
]