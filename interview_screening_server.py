import os
import psycopg2
from flask import Flask, request, Response
from dotenv import load_dotenv
from twilio.twiml.voice_response import VoiceResponse, Gather
from openai import OpenAI

load_dotenv()

app = Flask(__name__)

# -------- LLM Client --------
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# -------- PostgreSQL Connection --------
conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = conn.cursor()

# -------- Interview Questions --------
questions = [
    ("name", "What is your full name?"),
    ("city", "Which city are you currently located in?"),
    ("education", "What is your highest educational qualification?"),
    ("years_of_experience", "How many years of professional experience do you have?"),
    ("current_designation", "What is your current job role or designation?"),
    ("current_company", "Which company are you currently working for?"),
    ("programming_languages", "Which programming languages are you comfortable with?"),
    ("ai_experience", "Do you have experience with machine learning or generative AI?"),
    ("framework_experience", "Have you worked with frameworks like LangChain or LangGraph?"),
    ("current_salary", "What is your current salary?"),
    ("expected_salary", "What is your expected salary?"),
    ("notice_period", "What is your notice period?")
]

# -------- Session Storage --------
sessions = {}

# -------- Generate AI Question --------
def generate_question(question):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are an HR interviewer asking questions politely."},
            {"role": "user", "content": f"Ask this interview question politely: {question}"}
        ]
    )
    return response.choices[0].message.content


# -------- Save to PostgreSQL --------
def save_to_db(data):

    query = """
    INSERT INTO interview_candidates
    (name, city, education, years_of_experience, current_designation, current_company,
    programming_languages, ai_experience, framework_experience,
    current_salary, expected_salary, notice_period)

    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        data.get("name"),
        data.get("city"),
        data.get("education"),
        data.get("years_of_experience"),
        data.get("current_designation"),
        data.get("current_company"),
        data.get("programming_languages"),
        data.get("ai_experience"),
        data.get("framework_experience"),
        data.get("current_salary"),
        data.get("expected_salary"),
        data.get("notice_period"),
    )

    cursor.execute(query, values)
    conn.commit()


# -------- Start Call --------
@app.route("/voice", methods=["GET", "POST"])
def voice():

    call_sid = request.values.get("CallSid")

    if call_sid not in sessions:
        sessions[call_sid] = {"step": 0, "answers": {}}

    resp = VoiceResponse()

    step = sessions[call_sid]["step"]

    question = generate_question(questions[step][1])

    gather = Gather(
        input="speech",
        action="/process",
        method="POST",
        speechTimeout="auto"
    )

    gather.say(question, voice="alice")

    resp.append(gather)

    return Response(str(resp), mimetype="text/xml")


# -------- Process Response --------
@app.route("/process", methods=["POST"])
def process():

    call_sid = request.values.get("CallSid")
    user_input = request.values.get("SpeechResult", "")

    resp = VoiceResponse()

    if call_sid not in sessions:
        resp.redirect("/voice")
        return Response(str(resp), mimetype="text/xml")

    session = sessions[call_sid]
    step = session["step"]

    if step < len(questions):

        column = questions[step][0]

        session["answers"][column] = user_input

        session["step"] += 1

    # Ask next question
    if session["step"] < len(questions):

        resp.redirect("/voice")

    else:

        save_to_db(session["answers"])

        gather = Gather(
            input="speech",
            action="/end_call",
            method="POST"
        )

        gather.say("Thank you for answering all questions. Would you like to end this call?", voice="alice")

        resp.append(gather)

    return Response(str(resp), mimetype="text/xml")


# -------- End Call Logic --------
@app.route("/end_call", methods=["POST"])
def end_call():

    user_input = request.values.get("SpeechResult", "").lower()

    resp = VoiceResponse()

    if "yes" in user_input:

        resp.say("Thank you for your time. Goodbye!", voice="alice")
        resp.hangup()

    else:

        resp.say("Okay. Ending the call now. Goodbye!", voice="alice")
        resp.hangup()

    return Response(str(resp), mimetype="text/xml")


# -------- Run Server --------
if __name__ == "__main__":
    app.run(port=5000, debug=True)