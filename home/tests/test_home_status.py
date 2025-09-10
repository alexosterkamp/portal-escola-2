# /home/tests/test_home_status.py
import pytest
from django.urls import reverse

@pytest.mark.django_db
def test_home_status(client):
    resp = client.get(reverse("home:index"))
    assert resp.status_code == 200
    assert b"Escola do Legislativo" in resp.content
