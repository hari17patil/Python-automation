import pytest
import requests

def test_get_validation():
    head={
        #"content-type":"application/json",
        "Accept": "application/json"
    }
    users_url="https://fakerestapi.azurewebsites.net/api/v1/Activities/5"
    response=requests.get(url=users_url, headers=head)
    print(response.status_code)
    print(response.text)
    assert response.status_code == 200