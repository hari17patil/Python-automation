import json
import requests

base_url="https://reqres.in/api/users"

head={
    "Content-Type":"application/json",
}
with open("payload.json",'r') as file:
    payload =json.load(file)
response=requests.post(url=base_url,headers=head, json=payload)
print(response.headers.get('content-type'))
print(response.json())
print(response.status_code)