import pytest

from pytestframework.utils.api_client import API


@pytest.fixture(scope="module")
def api_client():
    return API()

def test_get_users(api_client):
    response = api_client.get("/users")
    assert response.status_code == 200
    assert len(response.json())>0
    print(response.json())
    print(response.status_code)