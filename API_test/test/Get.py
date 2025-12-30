import requests

head={
    'Accept':'text/plain'
}
response = requests.get("https://fakerestapi.azurewebsites.net/api/v1/Activities/5",headers=head)
print(response.status_code)

assert response.status_code == 200
print(response.json())
print(response.text)
if response.headers.get("content-type")=="application/json":
    print(response.json())
else:
    print("we have HTML type,Not json format")
    print(response.text)
