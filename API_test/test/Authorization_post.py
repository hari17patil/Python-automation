import requests
head={
    "content_type":"application/json",
    "Authorization":"Bearer f60ebc958c7b52e6a8910ec17f9c17f7f2a3c2185579dd8fbadff698188dcf88"
}
payload={
"id":201945,
"name":"Dron",
"email":"prajapat12345643454@halvorson.test",
"gender":"male",
"status":"active"
}
url= "https://gorest.co.in/public/v2/users"
response = requests.post(url, headers=head, json=payload)
print(response.status_code)
print(response.json())
assert response.status_code == 201
get_response=requests.get(url+'/'+str(response.json()["id"]), headers=head)
print(get_response.json())
assert get_response.status_code == 200