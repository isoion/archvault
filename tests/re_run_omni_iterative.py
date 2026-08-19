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

def call_gemini(system_prompt, user_message):
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"role": "user", "parts": [{"text": user_message}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "generationConfig": {"maxOutputTokens": 8192, "temperature": 0.4},
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(API_URL, data=data, headers=headers, method="POST")

    for _ in range(3): # retry logic
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                return body["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            print(f"Retrying due to error: {e}")
            time.sleep(2)
    return "[]"

def main():
    print("Running Omni Chunk Designer ITERATIVELY (Segment by Segment)...")
    
    with open(SCRIPT_FILE, "r", encoding="utf-8") as f:
        script_doc = json.loads(f.read())
        
    segments = script_doc.get("segments", [])
    all_chunks = []

    system = """You are an Expert AI Video Prompt Engineer for Google Omni Flash / Veo / Kling. 
Convert the provided SINGLE documentary segment into strict 10-second micro-chunks.
Each chunk must contain NO MORE than 20-25 words of narration.

For the `omni_prompt`, use this EXACT detailed structure:
[Visual]
Scene: [Action and subjects in photorealistic detail]
Camera: [Shot type, angle, movement, speed]
Lighting & Atmosphere: [Lighting type, mood]
Technical Specs: [16:9, 4K, 35mm lens, Cinematic]

[Audio]
Deep authoritative male documentary narrator voice saying EXACTLY: '[narration text]'

Output MUST be a valid JSON array of chunk objects:
[
  {
    "segment_id": "string",
    "chunk_index": number,
    "omni_prompt": "..."
  }
]
Output ONLY valid JSON without markdown formatting."""

    total_start = time.time()
    
    for seg in segments:
        seg_id = seg["id"]
        print(f"   Processing Segment: [{seg_id}] ...", end="", flush=True)
        
        user_msg = f"Segment to process:\n{json.dumps(seg, indent=2)}"
        result = call_gemini(system, user_msg)
        
        # Parse JSON
        content = result.strip()
        if content.startswith("```"): content = content.split("```", 1)[1]
        if content.startswith("json"): content = content[4:]
        if content.endswith("```"): content = content[:-3]
        content = content.strip()
        
        try:
            chunk_data = json.loads(content)
            all_chunks.extend(chunk_data)
            print(f" Done! (Generated {len(chunk_data)} chunks)")
        except json.JSONDecodeError:
            print(" Failed to parse JSON!")
            
    with open(PROMPT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, indent=2, ensure_ascii=False)
    
    print(f"\nAll segments processed in {time.time() - total_start:.1f}s!")
    print(f"Total chunks generated: {len(all_chunks)}")
    print(f"Saved to: {PROMPT_FILE}")

if __name__ == "__main__":
    main()
