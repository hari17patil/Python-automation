import requests

head={
    "Accept":"text/plain",
    "Content-type":"application/json"
}
requests_payload={
  "id": 10,
  "title": "Harish_sanjiv patil",
  "dueDate": "2025-12-17T18:20:29.487Z",
  "completed": True
}
response=requests.post("https://fakerestapi.azurewebsites.net/api/v1/Activities",headers=head, json=requests_payload)
print(response.status_code)
print(response.json())

data=response.json()#for verify the which we have receive in response
#print(data["id"])

assert response.status_code==200
assert data["id"]== 10