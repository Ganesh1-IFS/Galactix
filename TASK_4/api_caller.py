import requests
import json
from datetime import datetime
import os 
API_KEY = "AIzaSyDWzxzrVZx_xGDMkRrd3bG-9dy1FZpstrQ" 
API_URL = "https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent"
def call_ai_api(prompt_text):
    headers = {"Content-Type": "application/json"}
    request_data = {
        "contents": [{"role": "user", "parts": [{"text": prompt_text}]}],
        "generationConfig": { 
            "maxOutputTokens": 150 
        }
    }
    full_url = f"{API_URL}?key={API_KEY}"
    print(f"Sending prompt: '{prompt_text}' to Gemini API...")
    try:
        response = requests.post(full_url, headers=headers, data=json.dumps(request_data), timeout=30)
        response.raise_for_status() 
        response_json = response.json()
        # Parse the response
        if 'candidates' in response_json and response_json['candidates']:
            generated_text = response_json['candidates'][0]['content']['parts'][0]['text'].strip()
        else:
            generated_text = "API returned an empty response."
        log_entry = {"status_code": response.status_code, "full_response_log": response_json}
        return generated_text, log_entry
    except requests.exceptions.RequestException as err:
        print(f"An error occurred: {err}")
        return f"Error: {err}", {"error_type": "Connection", "details": str(err)}
if __name__ == "__main__":
    prompt_to_send = "Write a short, encouraging message about learning Python for AI/ML."
    ai_output, response_log = call_ai_api(prompt_to_send)
    print(f"\nAI GENERATED TEXT: {ai_output}")
    with open("response_log.json", 'w', encoding='utf-8') as f:
        json.dump(response_log, f, indent=4)
    print("--- Saved detailed response log to response_log.json ---")