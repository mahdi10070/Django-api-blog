from rest_framework.viewsets import ModelViewSet
from .serializers import BlogSerializer, CategorySerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.filters import SearchFilter
from ...models import Blog, Category
from django_filters.rest_framework import DjangoFilterBackend


class BlogViewSet(ModelViewSet):
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, ]
    queryset = Blog.objects.all()
    filter_backends = (DjangoFilterBackend,)
    filterset_fields = ('author', 'title')
    lookup_field = 'slug'

class CategoryBlogViewSet(ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly, ]
    queryset = Category.objects.all()
    lookup_field = 'slug'