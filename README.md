# 📞 Voice Bot — AI-Powered HR Interview Screening via Twilio

An automated voice bot that conducts HR screening interviews over a phone call using **Twilio**, **Groq (LLaMA 3.3)**, and **Flask**. Candidate responses are captured via speech recognition and saved to a **PostgreSQL** database.

---

## 🧠 How It Works

1. A call is triggered via `make_call.py` using the Twilio API.
2. Twilio hits your Flask server's `/voice` endpoint.
3. The bot asks a series of HR screening questions (politely rephrased by LLaMA 3.3 via Groq).
4. The candidate answers via speech — Twilio transcribes it automatically.
5. All answers are saved to a PostgreSQL table (`interview_candidates`).
6. The call ends gracefully after all questions are answered.

---

## 📁 Project Structure

```
Voice_bot_Twilio/
├── interview_screening_server.py  # Main Flask server — handles call flow & DB storage
├── make_call.py                   # Script to initiate an outbound call via Twilio
├── server.py                      # Earlier prototype (commented out — kept for reference)
├── requirements.txt               # Python dependencies
├── .env.example                   # Template for environment variables
├── .gitignore                     # Git ignore rules
└── README.md                      # This file
```

---

## ⚙️ Prerequisites

- Python 3.9+
- A [Twilio](https://www.twilio.com/) account with a phone number
- A [Groq](https://console.groq.com/) API key
- PostgreSQL running locally or on a server
- [ngrok](https://ngrok.com/) (to expose your local Flask server to Twilio)

---

## 🚀 Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Voice_bot_Twilio.git
cd Voice_bot_Twilio
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment variables

```bash
cp .env.example .env
```

Open `.env` and fill in your actual credentials:

```env
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
GROQ_API_KEY=your_groq_api_key

DB_HOST=localhost
DB_PORT=5432
DB_NAME=Screening_Candidates
DB_USER=postgres
DB_PASSWORD=your_db_password
```

### 4. Set up the PostgreSQL database

Run the following SQL to create the required table:

```sql
CREATE DATABASE "Screening_Candidates";

\c Screening_Candidates

CREATE TABLE interview_candidates (
    id SERIAL PRIMARY KEY,
    name TEXT,
    city TEXT,
    education TEXT,
    years_of_experience TEXT,
    current_designation TEXT,
    current_company TEXT,
    programming_languages TEXT,
    ai_experience TEXT,
    framework_experience TEXT,
    current_salary TEXT,
    expected_salary TEXT,
    notice_period TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### 5. Start the Flask server

```bash
python interview_screening_server.py
```

The server runs on `http://localhost:5000`.

### 6. Expose your server with ngrok

```bash
ngrok http 5000
```

Copy the HTTPS forwarding URL (e.g. `https://abc123.ngrok-free.app`) and update `make_call.py`:

```python
url="https://abc123.ngrok-free.app/voice",
```

### 7. Trigger the outbound call

Update `make_call.py` with the target phone number and your Twilio number, then run:

```bash
python make_call.py
```

---

## 🗣️ Interview Questions Asked

| Field | Question |
|---|---|
| Name | What is your full name? |
| City | Which city are you currently located in? |
| Education | What is your highest educational qualification? |
| Years of Experience | How many years of professional experience do you have? |
| Current Designation | What is your current job role or designation? |
| Current Company | Which company are you currently working for? |
| Programming Languages | Which programming languages are you comfortable with? |
| AI Experience | Do you have experience with machine learning or generative AI? |
| Framework Experience | Have you worked with frameworks like LangChain or LangGraph? |
| Current Salary | What is your current salary? |
| Expected Salary | What is your expected salary? |
| Notice Period | What is your notice period? |

---

## 🔒 Security Notes

- **Never commit your `.env` file.** It is listed in `.gitignore`.
- Rotate your Twilio and Groq keys if they have ever been pushed to a public repo.
- In production, store secrets in environment variables or a secrets manager (e.g. AWS Secrets Manager, HashiCorp Vault).

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Voice Calls | Twilio Programmable Voice |
| Speech Recognition | Twilio `<Gather input="speech">` |
| LLM (Question Rephrasing) | Groq — LLaMA 3.3 70B Versatile |
| Web Framework | Flask |
| Database | PostgreSQL + psycopg2 |
| Environment Config | python-dotenv |

---

## 📄 License

MIT License. Feel free to fork and adapt for your own use case.
