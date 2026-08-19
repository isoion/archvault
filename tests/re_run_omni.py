import json
import os
import sys
import time
import urllib.request
import urllib.error

GEMINI_API_KEY = "AIzaSyAsYi25Z-CY82nUdsG26mxJ1jh9yzNOffE"
MODEL = "gemini-2.5-flash"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={GEMINI_API_KEY}"

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "svalbard_run")
SCRIPT_FILE = os.path.join(OUTPUT_DIR, "02_script.json")
PROMPT_FILE = os.path.join(OUTPUT_DIR, "03_omni_prompts_detailed.json")

def call_gemini(system_prompt, user_message, max_tokens=8192):
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"role": "user", "parts": [{"text": user_message}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.4},
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(API_URL, data=data, headers=headers, method="POST")

    with urllib.request.urlopen(req, timeout=180) as resp:
        body = json.loads(resp.read().decode("utf-8"))
        return body["candidates"][0]["content"]["parts"][0]["text"]

def main():
    print("Re-running Omni Chunk Designer with ADVANCED Cinematography Prompts...")
    
    with open(SCRIPT_FILE, "r", encoding="utf-8") as f:
        script_doc = f.read()

    system = """You are an Expert AI Video Prompt Engineer for Google Omni Flash / Veo / Kling. 
Your goal is to convert a documentary script into strict 10-second micro-chunks with HIGHLY DETAILED professional video generation prompts.

Each chunk must contain NO MORE than 20-25 words of narration (to fit precisely in a 10s window).

For the `omni_prompt`, you must generate an incredibly detailed cinematography prompt using this EXACT structure:

[Visual]
Scene: [Describe the core action and subjects in highly descriptive, photorealistic detail]
Camera: [Specific shot type e.g., Drone sweeping wide shot, Macro close-up, Dutch angle, Dolly push-in. Include camera movement speed]
Lighting & Atmosphere: [Specific lighting e.g., Volumetric fog, Chiaroscuro, Golden hour, Neon cyberpunk, Gritty post-apocalyptic, Cinematic lighting]
Technical Specs: [e.g., 16:9 Aspect Ratio, 4K resolution, Photorealistic, 35mm anamorphic lens, Highly detailed, Cinematic color grading]

[Audio]
Deep authoritative male documentary narrator voice saying EXACTLY: '[narration text]'

Output MUST be a valid JSON array of chunk objects:
[
  {
    "segment_id": "hook",
    "chunk_index": 1,
    "omni_prompt": "[Visual]\\nScene: ...\\nCamera: ...\\nLighting & Atmosphere: ...\\nTechnical Specs: ...\\n\\n[Audio]\\nDeep authoritative male documentary narrator voice saying EXACTLY: '...'"
  }
]
Output ONLY valid JSON."""

    start = time.time()
    result = call_gemini(system, f"Chunk this script into advanced cinematic Omni Prompts:\n\n{script_doc}")
    
    content = result.strip()
    if content.startswith("```"): content = content.split("```", 1)[1]
    if content.startswith("json"): content = content[4:]
    if content.endswith("```"): content = content[:-3]
    
    with open(PROMPT_FILE, "w", encoding="utf-8") as f:
        f.write(content.strip())
    
    print(f"Done in {time.time() - start:.1f}s!")
    print(f"Saved to: {PROMPT_FILE}")

if __name__ == "__main__":
    main()
