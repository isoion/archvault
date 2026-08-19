import json
import os
import sys
import urllib.request
import urllib.error

GEMINI_API_KEY = "AIzaSyAsYi25Z-CY82nUdsG26mxJ1jh9yzNOffE"
MODEL = "gemini-2.5-flash"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={GEMINI_API_KEY}"

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "svalbard_run")
RESEARCH_FILE = os.path.join(OUTPUT_DIR, "01_research.json")
SCRIPT_FILE = os.path.join(OUTPUT_DIR, "02_script.json")
FACTCHECK_FILE = os.path.join(OUTPUT_DIR, "03_fact_check.json")

def call_gemini(system_prompt, user_message):
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"role": "user", "parts": [{"text": user_message}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "generationConfig": {"maxOutputTokens": 8192, "temperature": 0.2},
    }
    req = urllib.request.Request(API_URL, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=180) as resp:
        body = json.loads(resp.read().decode("utf-8"))
        return body["candidates"][0]["content"]["parts"][0]["text"]

def main():
    print("Running Fact Check for Svalbard...")
    with open(RESEARCH_FILE, "r", encoding="utf-8") as f:
        research = f.read()
    with open(SCRIPT_FILE, "r", encoding="utf-8") as f:
        script = f.read()

    system = """You are the ArchVault Fact Checker Agent.
Extract ALL quantitative claims, dates, names, and engineering explanations from the script.
Cross-reference each against the research dossier AND your own knowledge.
Output ONLY this JSON format:
{
  "total_claims": number,
  "passed": number,
  "failed": number,
  "uncertain": number,
  "pass_rate": float,
  "overall_verdict": "APPROVED" or "NEEDS_REVISION",
  "claims": [{"claim": "...", "verdict": "TRUE"|"FALSE"|"UNCERTAIN", "source": "..."}],
  "summary": "..."
}"""
    
    result = call_gemini(system, f"SCRIPT:\n{script}\n\nRESEARCH:\n{research}")
    
    content = result.strip()
    if content.startswith("```"): content = content.split("```", 1)[1]
    if content.startswith("json"): content = content[4:]
    if content.endswith("```"): content = content[:-3]
    
    with open(FACTCHECK_FILE, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print("Fact check done!")

if __name__ == "__main__":
    main()
