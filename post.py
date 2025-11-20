import requests
import json
#Api Endpoint
url="https://fastapi-todos-server.onrender.com/todos"

#payload data
payload={
    "title": "Buy groceries",   
    "description":"Enter amount of groceries"
}

#set the headers
headers={
    'Content-Type': 'application/json'
    }

#sent get request
response=requests.post(url, headers=headers, data=json.dumps(payload))

#Print the response
if response.status_code==200 or response.status_code==201:
    print("Data posted successfully:")
    print("Response Code:")
    print(response.json())
else:
    print("Failed to post data. Status code:", response.status_code)
    print("Response:", response.text)