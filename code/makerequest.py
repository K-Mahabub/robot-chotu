import requests

url = "https://YOUR-N8N-SERVER/webhook/data"

payload = {"text": "What is Your Name"}
files=[
  ('image',('test_image.png',open('test_image.png','rb'),'image/png'))
]
headers = {}

response = requests.request("POST", url, headers=headers, data=payload, files=files)

print(response.text)
