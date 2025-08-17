import os
import re
import smtplib
import ssl
from email.mime.text import MIMEText
from email.utils import formataddr
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

load_dotenv()

app = Flask(__name__, static_folder=None)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing in .env")
genai.configure(api_key=GEMINI_API_KEY)
MODEL = genai.GenerativeModel("gemini-1.5-flash")

EMAIL_HOST = os.getenv("EMAIL_HOST", "smtp.gmail.com")
EMAIL_PORT = os.getenv("EMAIL_PORT", 465)
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
FROM_NAME = os.getenv("FROM_NAME", "AI Notes Bot")

EMAIL_REGEX = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")

def validate_recipients(raw: str):
    emails = [e.strip() for e in (raw or "").split(",") if e.strip()]
    valid = [e for e in emails if EMAIL_REGEX.fullmatch(e)]
    return valid

def build_prompt(instruction: str, transcript: str) -> str:
    base = (
        "You are an AI meeting-notes assistant. Your task is to extract key information from a meeting transcript. "
        "Produce a clean, structured summary that follows the user's custom instruction. "
        "The output must be a simple list. Use a dash (-) and a space at the beginning of each list item. "
        "Do not use asterisks (*), numbers, or any other Markdown formatting.\n\n"
    )
    instruction_text = (
        f"Instruction:\n{instruction or 'Create a summary with key decisions, action items (owner + deadline), and risks/dependencies.'}\n\n"
    )
    transcript_text = f"Transcript:\n{transcript}"
    
    return base + instruction_text + transcript_text

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate_summary():
    transcript = (request.form.get("transcript") or "").strip()
    instruction = (request.form.get("instruction") or "").strip()

    if not transcript:
        return jsonify({"error": "Transcript is required"}), 400

    if len(transcript) > 200_000:
        return jsonify({"error": "Transcript too large. Please provide <= 200k characters."}), 413

    try:
        prompt = build_prompt(instruction, transcript)
        resp = MODEL.generate_content(prompt)
        summary = (resp.text or "").strip()
        if not summary:
            summary = "No summary generated. Try refining your instruction."
        return jsonify({"summary": summary})
    except Exception as e:
        return jsonify({"error": f"Generation failed: {str(e)}"}), 500

@app.route("/send", methods=["POST"])
def send_email():
    summary = (request.form.get("summary") or "").strip()
    recipients_raw = request.form.get("recipients") or ""
    subject = (request.form.get("subject") or "Meeting Summary").strip()

    if not summary:
        return jsonify({"error": "Summary is empty."}), 400

    recipients = validate_recipients(recipients_raw)
    if not recipients:
        return jsonify({"error": "Please provide at least one valid recipient email."}), 400

    if not (EMAIL_USER and EMAIL_PASSWORD):
        return jsonify({"error": "Email is not configured on the server."}), 500

    try:
        msg = MIMEText(summary, "plain", "utf-8")
        msg["Subject"] = subject
        msg["From"] = formataddr((FROM_NAME, EMAIL_USER))
        msg["To"] = ", ".join(recipients)

        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(EMAIL_HOST, EMAIL_PORT, context=context, timeout=20) as smtp:
            smtp.login(EMAIL_USER, EMAIL_PASSWORD)
            smtp.sendmail(EMAIL_USER, recipients, msg.as_string())

        return jsonify({"message": f"✅ Summary emailed to {', '.join(recipients)}"})
    except Exception as e:
        return jsonify({"error": f"❌ Email failed: {repr(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)