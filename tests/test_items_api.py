import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from apps.catalog.models import Category, CatalogItem

pytestmark = pytest.mark.django_db

def get_client():
    return APIClient()

def create_admin_user(email="admin@example.com", password="adminpass123"):
    User = get_user_model()
    return User.objects.create_superuser(username="admin", email=email, password=password)

def test_items_list_public():
    cat = Category.objects.create(name="Test")
    CatalogItem.objects.create(title="Item 1", category=cat)
    client = get_client()
    res = client.get("/api/items/")
    assert res.status_code == 200
    assert res.data["count"] == 1

def test_items_create_requires_admin():
    cat = Category.objects.create(name="Test")
    client = get_client()
    res = client.post("/api/items/", {"title": "New", "category_id": cat.id}, format="json")
    assert res.status_code in (401, 403)

def test_items_create_admin_success():
    cat = Category.objects.create(name="Test")
    admin = create_admin_user()
    client = get_client()
    client.force_authenticate(user=admin)
    res = client.post("/api/items/", {"title": "New Item", "category_id": cat.id}, format="json")
    assert res.status_code == 201
    assert CatalogItem.objects.count() == 1

def test_publish_action():
    cat = Category.objects.create(name="Test")
    item = CatalogItem.objects.create(title="Draft Item", category=cat, status=CatalogItem.Status.DRAFT)
    admin = create_admin_user()
    client = get_client()
    client.force_authenticate(user=admin)

    res = client.post(f"/api/items/{item.id}/publish/")
    assert res.status_code == 200
    item.refresh_from_db()
    assert item.status == CatalogItem.Status.PUBLISHED
