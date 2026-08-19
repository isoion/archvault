"""
ArchVault Production Pipeline Test — Video Prompt Designer & Voice Audio Synthesis
Uses Gemini API for video prompt engineering and Edge-TTS for realistic documentary voice synthesis.
"""

import json
import os
import sys
import time
import re
import asyncio
import urllib.request
import urllib.error

# --- Configuration ---
GEMINI_API_KEY = "AIzaSyAsYi25Z-CY82nUdsG26mxJ1jh9yzNOffE"
MODEL = "gemini-2.5-flash"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={GEMINI_API_KEY}"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEST_RUN_DIR = os.path.join(BASE_DIR, "output", "test_run")
AUDIO_OUTPUT_DIR = os.path.join(TEST_RUN_DIR, "audio")
os.makedirs(AUDIO_OUTPUT_DIR, exist_ok=True)

SCRIPT_FILE = os.path.join(TEST_RUN_DIR, "02_script.json")


def call_gemini(system_prompt, user_message, max_tokens=8192):
    """Send a request to Gemini API and return text."""
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"role": "user", "parts": [{"text": user_message}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.7},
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
            return "ERROR: No candidates returned"
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        print(f"\nAPI Error {e.code}: {error_body[:500]}")
        sys.exit(1)


def header(title):
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}")


# --- Stage 4: Video Prompt Designer ---
def run_video_prompt_designer(script_data):
    header("[STAGE 4] Video Prompt Designer Agent")
    print("   Generating optimized video prompts for Veo 3.1 / Kling 3.0...")
    print("   Running...", end="", flush=True)

    system = """You are the ArchVault Video Prompt Designer, an expert in AI generative cinematography for models like Google Veo 3.1, Kling 3.0, and Runway Gen-4.5.

Task:
Convert the visual descriptions of each documentary segment into highly detailed, prompt-engineered video generation prompts.

Output MUST be a valid JSON array of video prompts:
[
  {
    "segment_id": "hook",
    "scene_number": 1,
    "target_model": "Google Veo 3.1",
    "primary_prompt": "Cinematic aerial 4K shot descending from 500ft over Chicago downtown skyscrapers at dusk...",
    "camera_motion": {
      "type": "descending_crane",
      "speed": "slow",
      "lens": "35mm anamorphic, shallow depth of field"
    },
    "lighting": "Golden hour twilight, neon city reflections, volumetric fog",
    "negative_prompt": "cartoon, 3D render artifacts, blurry, low resolution, text, watermark, deformed buildings",
    "aspect_ratio": "16:9",
    "duration_sec": 5,
    "b_roll_variants": [
      "Alternative shot angle description for cutaways"
    ]
  }
]

Quality rules:
- Prompts must be descriptive, cinematic, photorealistic, and specify camera choreography.
- Output ONLY valid JSON."""

    user_msg = f"Generate detailed AI video generation prompts for this documentary script:\n\n{json.dumps(script_data, indent=2)}"

    start = time.time()
    result = call_gemini(system, user_msg)
    elapsed = time.time() - start

    print(f" Done! ({elapsed:.1f}s)")
    
    # Save output
    prompt_file = os.path.join(TEST_RUN_DIR, "04_video_prompts.json")
    with open(prompt_file, "w", encoding="utf-8") as f:
        f.write(result)
    print(f"   >> Saved: {prompt_file}")
    
    return result


# --- Stage 5: Voice & Audio Agent (TTS Synthesis) ---
async def generate_voice_clips(script_data):
    header("[STAGE 5] Voice & Audio Agent (TTS Synthesis)")
    print("   Voice: en-US-ChristopherNeural (Authoritative Documentary Baritone)")
    print("   Synthesizing narration audio files...")

    try:
        import edge_tts
    except ImportError:
        print("   edge-tts not available, skipping audio file generation.")
        return

    voice = "en-US-ChristopherNeural"
    segments = script_data.get("segments", [])

    audio_manifest = []

    for seg in segments:
        seg_id = seg.get("id", "seg")
        order = seg.get("order", 0)
        raw_narration = seg.get("narration", "")

        # Clean audio tags for TTS ([PAUSE 1s] -> silence / commas, [whispers] -> clean text)
        clean_text = re.sub(r'\[PAUSE\s+[\d\.]+s?\]', ' ... ', raw_narration, flags=re.IGNORECASE)
        clean_text = re.sub(r'\[(whispers|slowly|triumphantly|calmly)\]', '', clean_text, flags=re.IGNORECASE)
        clean_text = re.sub(r'\s+', ' ', clean_text).strip()

        filename = f"{order:02d}_{seg_id}.mp3"
        filepath = os.path.join(AUDIO_OUTPUT_DIR, filename)

        print(f"   Generating: [{seg_id}] -> {filename} ...", end="", flush=True)

        communicate = edge_tts.Communicate(clean_text, voice=voice, rate="-4%", pitch="-2Hz")
        await communicate.save(filepath)

        print(" Done!")

        audio_manifest.append({
            "segment_id": seg_id,
            "order": order,
            "filename": filename,
            "filepath": filepath,
            "text": clean_text,
            "tone": seg.get("narration_tone", "Neutral")
        })

    manifest_file = os.path.join(TEST_RUN_DIR, "05_audio_manifest.json")
    with open(manifest_file, "w", encoding="utf-8") as f:
        json.dump(audio_manifest, f, indent=2)
    print(f"   >> Audio Manifest Saved: {manifest_file}")


def main():
    print("+" + "-"*68 + "+")
    print("|  ArchVault Production Stage — Video Prompts & Voice Synthesis      |")
    print("+" + "-"*68 + "+")

    # Load Script
    if not os.path.exists(SCRIPT_FILE):
        print(f"Error: {SCRIPT_FILE} not found. Please run test_pipeline_e2e.py first.")
        return

    with open(SCRIPT_FILE, "r", encoding="utf-8") as f:
        content = f.read().strip()
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
        script_data = json.loads(content)

    # 1. Run Video Prompt Designer
    run_video_prompt_designer(script_data)

    # 2. Run Voice Audio Generation
    asyncio.run(generate_voice_clips(script_data))

    header("PRODUCTION TEST COMPLETE")
    print(f"   Output Directory: {TEST_RUN_DIR}")
    print(f"   Generated files:")
    print(f"     - 04_video_prompts.json (Veo 3.1/Kling Prompts)")
    print(f"     - audio/ (MP3 files for all 7 segments)")
    print(f"     - 05_audio_manifest.json")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
