import django_filters
from .models import CatalogItem

class CatalogItemFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(field_name="title", lookup_expr="icontains")
    category = django_filters.NumberFilter(field_name="category_id")
    status = django_filters.CharFilter(field_name="status")

    class Meta:
        model = CatalogItem
        fields = ("title", "category", "status")
