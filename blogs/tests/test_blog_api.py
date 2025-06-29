import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from datetime import datetime

from accounts.models import User


@pytest.fixture()
def client():
    client = APIClient()
    return client

@pytest.fixture()
def create_user():
    user = User.objects.create_user(email = 'mahdi@gmail.com', password='mahdi123', is_verify = True)
    return user
@pytest.mark.django_db
class TestListBlogs:
    client = APIClient()
    def test_list_blogs_status_200(self, client):
        url = reverse('api:blogs-list')
        response = client.get(url)
        assert response.status_code == 200


    def test_create_blog_status_401(self, client, create_user):
        url = reverse('api:blogs-list')
        data = {
            'title' : 'ali',
            'description' : 'hahahaha',
            'content' : 'heheheheh koft',
            'created_at' : datetime.now()
        }
        response = client.post(url, data = data)
        assert response.status_code == 401

    def test_create_blog_status_201(self, client, create_user):
        url = reverse('api:blogs-list')
        data = {
            'title' : 'ali',
            'description' : 'hahahaha',
            'content' : 'heheheheh koft',
            'created_at' : datetime.now(),
            'updated_at' : datetime.now(),
        }
        user = create_user
        client.force_login(user)
        response = client.post(url, data = data)
        print(response.status_code)
        assert response.status_code == 201

