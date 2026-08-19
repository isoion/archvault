"""
Svalbard Omni Pipeline Test
Runs Research -> Script -> Omni Chunk Designer
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error

# --- Configuration ---
GEMINI_API_KEY = "AIzaSyAsYi25Z-CY82nUdsG26mxJ1jh9yzNOffE"
MODELS_TO_TRY = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-pro", "gemini-2.5-flash"]
WORKING_MODEL = None

TEST_TOPIC = "The Svalbard Global Seed Vault - The Doomsday Vault Engineered to Outlast Humanity"

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "svalbard_run")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def call_gemini(system_prompt, user_message, max_tokens=8192):
    global WORKING_MODEL
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"role": "user", "parts": [{"text": user_message}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.5},
    }

    data = json.dumps(payload).encode("utf-8")
    models_to_test = [WORKING_MODEL] if WORKING_MODEL else MODELS_TO_TRY

    last_error = None
    for model in models_to_test:
        if not model:
            continue
        api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={GEMINI_API_KEY}"
        req = urllib.request.Request(api_url, data=data, headers=headers, method="POST")

        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                candidates = body.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    WORKING_MODEL = model
                    return "".join(p.get("text", "") for p in parts)
                return "ERROR: No candidates returned"
        except urllib.error.HTTPError as e:
            error_body = e.read().decode("utf-8")
            last_error = f"Model {model} failed: {error_body[:200]}"
            continue
        except Exception as e:
            last_error = str(e)
            continue
    print(f"\nAPI Error: {last_error}")
    sys.exit(1)


def save_output(filename, content):
    path = os.path.join(OUTPUT_DIR, filename)
    
    # Clean markdown formatting if present
    content_to_save = content.strip()
    if content_to_save.startswith("```"):
        content_to_save = content_to_save.split("```", 1)[1]
        if content_to_save.startswith("json"):
            content_to_save = content_to_save[4:]
        if content_to_save.endswith("```"):
            content_to_save = content_to_save[:-3]
    
    with open(path, "w", encoding="utf-8") as f:
        f.write(content_to_save.strip())
    print(f"   >> Saved: {path}")


def run_research():
    print("\n[STAGE 1] Research Agent")
    print(f"   Topic: {TEST_TOPIC}")
    print("   Running...", end="", flush=True)

    system = """You are an expert Research Agent. Output MUST be valid JSON:
{
  "topic": "string",
  "basic_facts": {"location": "string", "completion_date": "string", "cost": "string", "dimensions": "string"},
  "historical_context": "string (Why it was built)",
  "engineering_challenge": "string (Tension: The impossibilities)",
  "innovation": "string (Pivot: The genius solutions)",
  "fascinating_trivia": ["string", "string", "string"],
  "timeline": [{"year": "string", "event": "string"}],
  "sources": [{"name": "string", "type": "string"}]
}
Output ONLY JSON."""

    result = call_gemini(system, f"Research this topic thoroughly: {TEST_TOPIC}")
    print(" Done!")
    save_output("01_research.json", result)
    return result


def run_script_writer(research_doc):
    print("\n[STAGE 2] Script Writer Agent")
    print("   Running...", end="", flush=True)

    system = """You are a master documentary script writer. Follow the exact JSON structure:
{
  "title": "string",
  "total_duration_sec": 360,
  "segments": [
    {
      "id": "hook", "order": 1, "duration_sec": 20,
      "narration": "string (punchy spoken text)", "narration_tone": "string",
      "visual_description": "string", "visual_style": "string", "transition": "string"
    },
    { "id": "setup", "order": 2, "duration_sec": 50, "narration": "...", "narration_tone": "...", "visual_description": "...", "visual_style": "...", "transition": "..." },
    { "id": "tension", "order": 3, "duration_sec": 80, "narration": "...", "narration_tone": "...", "visual_description": "...", "visual_style": "...", "transition": "..." },
    { "id": "pivot", "order": 4, "duration_sec": 40, "narration": "...", "narration_tone": "...", "visual_description": "...", "visual_style": "...", "transition": "..." },
    { "id": "payoff", "order": 5, "duration_sec": 90, "narration": "...", "narration_tone": "...", "visual_description": "...", "visual_style": "...", "transition": "..." },
    { "id": "conclusion", "order": 6, "duration_sec": 40, "narration": "...", "narration_tone": "...", "visual_description": "...", "visual_style": "...", "transition": "..." },
    { "id": "cta", "order": 7, "duration_sec": 10, "narration": "...", "narration_tone": "...", "visual_description": "...", "visual_style": "...", "transition": "none" }
  ]
}
Rules: Use short sentences. Build extreme tension about protecting seeds from apocalypse. Output ONLY JSON."""

    result = call_gemini(system, f"Write a script using this research:\n\n{research_doc}")
    print(" Done!")
    save_output("02_script.json", result)
    return result


def run_omni_chunker(script_doc):
    print("\n[STAGE 3] Omni Chunk Designer")
    print("   Running...", end="", flush=True)

    system = """You are the ArchVault Omni Chunk Designer. Convert the script into 10-second maximum generation chunks for Omni Flash.
Each chunk must contain a maximum of 20-25 words of narration.
Output MUST be a valid JSON array of chunk objects:
[
  {
    "segment_id": "hook",
    "chunk_index": 1,
    "omni_prompt": "[Visual] Dramatic cinematic shot... [Audio] Deep authoritative male documentary narrator saying EXACTLY: '...text...'"
  }
]
Output ONLY valid JSON."""

    result = call_gemini(system, f"Chunk this script:\n\n{script_doc}", max_tokens=8192)
    print(" Done!")
    save_output("03_omni_prompts.json", result)
    return result


def main():
    print("+" + "-"*68 + "+")
    print(f"|  Test: {TEST_TOPIC[:55]}... |")
    print("+" + "-"*68 + "+")
    
    total_start = time.time()
    research = run_research()
    script = run_script_writer(research)
    omni = run_omni_chunker(script)
    
    print(f"\nAll Done in {time.time()-total_start:.1f}s")

if __name__ == "__main__":
    main()
