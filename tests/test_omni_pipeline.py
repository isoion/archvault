"""
ArchVault Production Pipeline Test — Omni Flash Micro-Segmentation
Uses Gemini API to chunk a documentary script into strict max 10-second Omni Prompts.
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error

GEMINI_API_KEY = "AIzaSyAsYi25Z-CY82nUdsG26mxJ1jh9yzNOffE"
MODEL = "gemini-2.5-flash"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={GEMINI_API_KEY}"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEST_RUN_DIR = os.path.join(BASE_DIR, "output", "test_run")
SCRIPT_FILE = os.path.join(TEST_RUN_DIR, "02_script.json")

def call_gemini(system_prompt, user_message, max_tokens=8192):
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"role": "user", "parts": [{"text": user_message}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.3},
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(API_URL, data=data, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            candidates = body.get("candidates", [])
            if candidates:
                parts = candidates[0].get("content", {}).get("parts", [])
                return "".join(p.get("text", "") for p in parts)
            return "ERROR"
    except Exception as e:
        print(f"API Error: {e}")
        sys.exit(1)

def run_omni_chunk_designer(script_data):
    print("\n======================================================================")
    print("  [STAGE 4] Omni Chunk Designer (Video + Audio combined)")
    print("======================================================================")
    print("   Breaking script into max 10-second chunks for Omni Flash...")
    
    system = """You are the ArchVault Omni Chunk Designer. Your job is to format a documentary script for Google's Omni Flash API, which generates Video and Audio SIMULTANEOUSLY but has a strict 10-second maximum generation limit.

Instructions:
1. Read the provided documentary script segments.
2. Break down each segment's narration into "Micro-Chunks".
3. A Micro-Chunk MUST contain a maximum of 20-25 words of narration (which equates to exactly 8-10 seconds of spoken audio).
4. For each chunk, design a unified prompt that describes both the Visuals and the Audio.
5. Audio Voice MUST always be specified as: "Deep authoritative male documentary narrator voice saying EXACTLY: '[narration text]'"

Output MUST be a valid JSON array of chunk objects:
[
  {
    "segment_id": "hook",
    "chunk_index": 1,
    "estimated_duration_sec": 8,
    "omni_prompt": "[Visual] Cinematic aerial 4K shot descending over Chicago downtown skyscrapers at dusk. Golden hour lighting. [Audio] Deep authoritative male documentary narrator saying EXACTLY: 'Right here, beneath Chicago, there's something most people never notice.'"
  },
  {
    "segment_id": "hook",
    "chunk_index": 2,
    "estimated_duration_sec": 10,
    "omni_prompt": "[Visual] Dark, stylized animated cross-section of a modern city... [Audio] Deep authoritative male documentary narrator saying EXACTLY: 'Forty feet down, a colossal network of tunnels snakes through the earth.'"
  }
]

Quality Rules:
- STRICTLY chunk narration so it takes NO MORE than 10 seconds to read.
- DO NOT skip any narration.
- Output ONLY valid JSON, no markdown formatting."""

    user_msg = f"Convert this script into 10-second Omni Prompts:\n\n{json.dumps(script_data, indent=2)}"

    start = time.time()
    result = call_gemini(system, user_msg)
    elapsed = time.time() - start

    print(f"   Done! ({elapsed:.1f}s)")
    
    # Save output
    prompt_file = os.path.join(TEST_RUN_DIR, "04_omni_prompts.json")
    with open(prompt_file, "w", encoding="utf-8") as f:
        # cleanup markdown if present
        content = result.strip()
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
        f.write(content.strip())
    print(f"   >> Saved Omni Prompts to: {prompt_file}")
    
    # Print a sample of the first 3 chunks to verify
    try:
        data = json.loads(content.strip())
        print("\n   --- Preview of first 3 Omni Chunks ---")
        for chunk in data[:3]:
            print(f"\n   [Segment: {chunk.get('segment_id')} | Chunk: {chunk.get('chunk_index')} | Time: ~{chunk.get('estimated_duration_sec')}s]")
            print(f"   Prompt: {chunk.get('omni_prompt')}")
    except Exception as e:
        print(f"Error parsing preview: {e}")

def main():
    if not os.path.exists(SCRIPT_FILE):
        print(f"Error: {SCRIPT_FILE} not found.")
        return

    with open(SCRIPT_FILE, "r", encoding="utf-8") as f:
        content = f.read().strip()
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
        script_data = json.loads(content)

    run_omni_chunk_designer(script_data)

if __name__ == "__main__":
    main()
