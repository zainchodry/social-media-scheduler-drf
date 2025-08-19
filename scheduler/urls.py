from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SocialAccountViewSet, CategoryViewSet, TagViewSet, PostViewSet



router = DefaultRouter()
router.register(r'social-accounts', SocialAccountViewSet, basename='socialaccount')
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'tags', TagViewSet, basename='tag')
router.register(r'posts', PostViewSet, basename='post')

urlpatterns = [
    path('', include(router.urls)),
]
