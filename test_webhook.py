import requests

user_message = "Can you tell me about black holes in 3-4 lines"

request_message = {"message": user_message}

url = "https://sudhanshushukla.app.n8n.cloud/webhook-test/8b612604-b15c-4fd8-b5af-a7caf0f99545"

response = requests.post(url, json=request_message)

print(response.status_code)

print(response.json()[0]["output"])



# print("Status Code:", response.status_code)

# data = response.json()
# print("Full Response:", data)   # 🔥 Always print this while debugging

# # Safe extraction
# if "output" in data:
#     print("Bot:", data["output"])
# elif "message" in data:
#     print("Bot:", data["message"])
# else:
#     print("Unknown response format")