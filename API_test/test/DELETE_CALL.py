import requests

head={
    "Accept": "text/plain",
    "Content-type": "application/json"
}

response=requests.delete("https://fakerestapi.azurewebsites.net/api/v1/Authors/14", headers=head)
print(response.status_code)#
assert response.status_code == 200
response_get=requests.delete("https://fakerestapi.azurewebsites.net/api/v1/Authors/14", headers=head)
assert response_get.status_code == 200
print(response_get.status_code)
print(response_get.text)#empty
if response.status_code == 200:
    print("Deleted successfully")
    try:
        print(response.json())
        print("Response is present")
    except Exception as e:
        print(e)
else:
    print("Delete failed with status:", response.status_code)
    print(response.text)


