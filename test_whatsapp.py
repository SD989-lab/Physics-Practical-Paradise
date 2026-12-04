
import json
import urllib.request
import urllib.error
import getpass

# Meta WhatsApp API details
PHONE_NUMBER_ID = "1432790746591678"
GRAPH_VERSION = "v25.0"

# Get credentials privately
token = getpass.getpass("Enter Meta access token: ")

# Get recipient number
to_number = input("Enter recipient WhatsApp number: ")
to_number = to_number.replace("+", "").replace(" ", "").replace("-", "")

# API endpoint
url = (
    f"https://graph.facebook.com/"
    f"{GRAPH_VERSION}/{PHONE_NUMBER_ID}/messages"
)

# WhatsApp test message
payload = {
    "messaging_product": "whatsapp",
    "to": to_number,
    "type": "template",
    "template": {
        "name": "hello_world",
        "language": {
            "code": "en_US"
        }
    }
}

# Prepare request
request = urllib.request.Request(
    url,
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    },
    method="POST"
)

# Send message
try:
    with urllib.request.urlopen(request) as response:
        print("\nSUCCESS!")
        print("HTTP Status:", response.status)
        print(response.read().decode())

except urllib.error.HTTPError as error:
    print("\nMESSAGE FAILED!")
    print("HTTP Status:", error.code)
    print(error.read().decode())

except urllib.error.URLError as error:
    print("\nCONNECTION FAILED!")
    print(error.reason)










