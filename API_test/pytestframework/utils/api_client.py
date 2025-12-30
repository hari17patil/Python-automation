import requests

class API:
    Base_url ="https://reqres.in"
    def __init__(self):
        self.head={
            "content-type": "application/json",
        }
    def get(self,endpoints):
        url= f"{self.Base_url}/{endpoints}"
        response = requests.get(url,headers=self.head)
        return response