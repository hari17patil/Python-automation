import requests

head={
    'Accept':'text/plain'
}
print("Before update")
response = requests.get("https://fakerestapi.azurewebsites.net/api/v1/Activities/13",headers=head)#13
print(response.status_code)

assert response.status_code == 200
print(response.json())

header={
    'Accept':'application/json',
    'Content-Type':'application/json'
}
put_payload={
  "id": 14,
  "title": "Harish_sanjiv patil",
  "dueDate": "2025-12-17T18:20:29.487Z",
  "completed": True
}
print("After update")
responsePut=requests.put("https://fakerestapi.azurewebsites.net/api/v1/Activities/13",
                         headers=header, json=put_payload)#13
print(responsePut.status_code)
print(responsePut.json())
