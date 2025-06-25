from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views


app_name = 'api'
router = DefaultRouter()
router.register('blogs', views.BlogViewSet, basename= 'blogs')
router.register('categories', views.CategoryBlogViewSet, basename= 'categories')

urlpatterns = router.urls