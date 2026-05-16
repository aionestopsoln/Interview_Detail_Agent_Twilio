# import os
# from flask import Flask, request, Response
# from dotenv import load_dotenv
# from twilio.twiml.voice_response import VoiceResponse, Gather
# from openai import OpenAI

# load_dotenv()

# app = Flask(__name__)


# client = OpenAI(
#     api_key=os.getenv("GROQ_API_KEY"),
#     base_url="https://api.groq.com/openai/v1"
# )

# def generate_reply(user_input):
#     response = client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=[
#             {"role": "system", "content": "You are a helpful voice assistant. Keep replies short."},
#             {"role": "user", "content": user_input}
#         ]
#     )
#     return response.choices[0].message.content

# # --- Initial call handler ---
# @app.route("/voice", methods=["GET", "POST"])
# def voice():
#     resp = VoiceResponse()

#     gather = Gather(
#         input="speech",
#         action="/process",
#         method="POST",
#         speechTimeout="auto"
#     )

#     gather.say("Hello! You can talk to me. What would you like to say?", voice="alice")
#     resp.append(gather)

#     resp.redirect("/voice")  # fallback if no speech

#     return Response(str(resp), mimetype="text/xml")

# # --- Process user speech ---
# @app.route("/process", methods=["POST"])
# def process():
#     user_input = request.values.get("SpeechResult", "")

#     resp = VoiceResponse()

#     if not user_input:
#         resp.say("I didn't catch that. Please say something.", voice="alice")
#         resp.redirect("/voice")
#         return Response(str(resp), mimetype="text/xml")

#     reply = generate_reply(user_input)

#     resp.say(reply, voice="alice")

#     # Continue conversation loop
#     resp.redirect("/voice")

#     return Response(str(resp), mimetype="text/xml")

# # --- Run server ---
# if __name__ == "__main__":
#     app.run(port=5000, debug=True)
