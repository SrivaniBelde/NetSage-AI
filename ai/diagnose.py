import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def diagnose_network(symptom, show_output, notes):

    prompt = f"""
You are an expert Cisco Network Troubleshooting Assistant.

Analyze the following information.

Network Symptom:
{symptom}

Show Command Outputs:
{show_output}

Packet Tracer Notes:
{notes}

Return ONLY JSON in this format.

{{
"root_cause":"",
"osi_layer":"",
"confidence":"",
"evidence":"",
"next_command":"",
"fix_steps":""
}}

Do not return markdown.
Do not explain anything outside JSON.
"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "").strip()

    return json.loads(text)