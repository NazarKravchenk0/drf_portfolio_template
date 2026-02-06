from drf_spectacular.utils import extend_schema, OpenApiParameter
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .filters import CatalogItemFilter
from .models import Category, CatalogItem
from .permissions import IsAdminOrReadOnly
from .serializers import CategorySerializer, CatalogItemSerializer

@extend_schema(tags=["Categories"])
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = (IsAdminOrReadOnly,)
    search_fields = ("name",)
    ordering_fields = ("name",)

@extend_schema(
    tags=["Catalog items"],
    parameters=[
        OpenApiParameter(name="title", description="Filter by title (icontains).", required=False, type=str),
        OpenApiParameter(name="category", description="Filter by category id.", required=False, type=int),
        OpenApiParameter(name="status", description="Filter by status: draft|published.", required=False, type=str),
        OpenApiParameter(name="search", description="Search by title/description.", required=False, type=str),
        OpenApiParameter(name="ordering", description="Order by created_at or title. Example: -created_at", required=False, type=str),
    ],
)
class CatalogItemViewSet(viewsets.ModelViewSet):
    queryset = CatalogItem.objects.select_related("category").all()
    serializer_class = CatalogItemSerializer
    permission_classes = (IsAdminOrReadOnly,)
    filterset_class = CatalogItemFilter
    search_fields = ("title", "description")
    ordering_fields = ("created_at", "title")

    @action(detail=True, methods=["post"])
    def publish(self, request, pk=None):
        item = self.get_object()
        item.status = CatalogItem.Status.PUBLISHED
        item.save(update_fields=["status", "updated_at"])
        return Response({"status": "published"}, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"])
    def unpublish(self, request, pk=None):
        item = self.get_object()
        item.status = CatalogItem.Status.DRAFT
        item.save(update_fields=["status", "updated_at"])
        return Response({"status": "draft"}, status=status.HTTP_200_OK)
