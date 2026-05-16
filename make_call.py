import os
from dotenv import load_dotenv
load_dotenv()
from twilio.rest import Client

# Find your Account SID and Auth Token at twilio.com/console
# and set the environment variables. See http://twil.io/secure
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
client = Client(account_sid, auth_token)

call = client.calls.create(
    url="https://remindful-graveyard-reclaim.ngrok-free.dev/voice",
    to="+916291274298",
    from_="+12708221409",
)

print(call.sid)
