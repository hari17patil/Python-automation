import requests
import json

url= "https://gorest.co.in/public/v2/users/8303155"

head={
    "content-type":"application/json",
    "Authorization":"Bearer f60ebc958c7b52e6a8910ec17f9c17f7f2a3c2185579dd8fbadff698188dcf88"
}

payload={
    "name" : "harish patil",
    "gender" : "female"
}
response=requests.get(url, headers=head,json=payload)
print(response.status_code)
print(response.headers.get("content-type"))
print(response.json())
data=response.json()
print(data.get("updatedAt"))
assert response.status_code==200
if response.status_code==200:
    print("Update saccessfull")
else:
    print("Update failed")