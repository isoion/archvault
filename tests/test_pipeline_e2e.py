"""
ArchVault Pipeline Test — Research -> Script -> Fact Check
Uses Gemini API (Google) to run the first 3 content agents end-to-end.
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

TEST_TOPIC = "The Chicago Tunnel System - The Secret Freight Network 40 Feet Below Downtown"

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "test_run")
os.makedirs(OUTPUT_DIR, exist_ok=True)

WORKING_MODEL = None


def call_gemini(system_prompt, user_message, max_tokens=8192):
    """Send a request to Gemini API with fallback across model names."""
    global WORKING_MODEL
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"role": "user", "parts": [{"text": user_message}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.7},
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
            last_error = f"Model {model} failed (HTTP {e.code}): {error_body[:300]}"
            continue
        except Exception as e:
            last_error = str(e)
            continue

    print(f"\nAPI Error across all models: {last_error}")
    sys.exit(1)


def save_output(filename, content):
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"   >> Saved: {path}")


def header(title):
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}")


# --- Agent 1: Research ---
def run_research(topic):
    header("[STAGE 1] Research Agent")
    print(f"   Topic: {topic}")
    print(f"   Running...", end="", flush=True)

    system = """You are the ArchVault Research Agent, an expert in architecture, civil engineering, and historical construction.

Your output MUST be a valid JSON object with these sections:
{
  "topic": "string",
  "basic_facts": {
    "location": "string",
    "completion_date": "string",
    "cost": "string",
    "primary_engineer": "string",
    "dimensions": "string"
  },
  "historical_context": "string (2-3 paragraphs explaining WHY it was built)",
  "engineering_challenge": "string (2-3 paragraphs on what made it nearly impossible)",
  "innovation": "string (2-3 paragraphs on the breakthrough solution)",
  "fascinating_trivia": ["string", "string", "string", "string", "string"],
  "timeline": [{"year": "string", "event": "string"}],
  "key_statistics": [{"stat": "string", "value": "string"}],
  "sources": [{"name": "string", "type": "string"}]
}

Quality criteria:
- Minimum 3 distinct sources
- Use EXACT numbers wherever possible
- Focus heavily on the tension (the problem) and the pivot (the solution)
- Include at least 5 mind-blowing statistics or surprising facts
- Output ONLY the JSON, no markdown code blocks"""

    user_msg = f"Research this topic thoroughly for an architecture documentary: {topic}"

    start = time.time()
    result = call_gemini(system, user_msg)
    elapsed = time.time() - start

    print(f" Done! ({elapsed:.1f}s, Model: {WORKING_MODEL})")
    save_output("01_research.json", result)
    return result


# --- Agent 2: Script Writer ---
def run_script_writer(research_doc):
    header("[STAGE 2] Script Writer Agent")
    print(f"   Structure: Hook > Setup > Tension > Pivot > Payoff > Conclusion > CTA")
    print(f"   Running...", end="", flush=True)

    system = """You are the ArchVault Script Writer, a master documentary storyteller in the style of Kurzgesagt meets Discovery Channel. You write scripts for US/Latin America audiences.

You MUST follow the ArchVault documentary format with this EXACT JSON structure:
{
  "title": "string (compelling YouTube title)",
  "thumbnail_text": "string (3-5 word overlay for thumbnail)",
  "language": "en",
  "total_duration_sec": 360,
  "segments": [
    {
      "id": "hook",
      "name": "The Hook",
      "order": 1,
      "duration_sec": 20,
      "narration": "string (the spoken narration text)",
      "narration_tone": "Mysterious, Urgent",
      "visual_description": "string (what the viewer sees on screen)",
      "visual_style": "cinematic, dramatic lighting",
      "transition": "abrupt_cut"
    },
    { "id": "setup", "name": "The Setup", "order": 2, "duration_sec": 50, "narration": "...", "narration_tone": "Informative, Grounded", "visual_description": "...", "visual_style": "...", "transition": "..." },
    { "id": "tension", "name": "The Tension", "order": 3, "duration_sec": 80, "narration": "...", "narration_tone": "Tense, Foreboding", "visual_description": "...", "visual_style": "...", "transition": "..." },
    { "id": "pivot", "name": "The Pivot", "order": 4, "duration_sec": 40, "narration": "...", "narration_tone": "Inspiring, Aha-moment", "visual_description": "...", "visual_style": "...", "transition": "..." },
    { "id": "payoff", "name": "The Payoff", "order": 5, "duration_sec": 90, "narration": "...", "narration_tone": "Triumphant, Grandiose", "visual_description": "...", "visual_style": "...", "transition": "..." },
    { "id": "conclusion", "name": "The Conclusion", "order": 6, "duration_sec": 40, "narration": "...", "narration_tone": "Reflective, Awe-inspiring", "visual_description": "...", "visual_style": "...", "transition": "..." },
    { "id": "cta", "name": "Call to Action", "order": 7, "duration_sec": 10, "narration": "...", "narration_tone": "Conversational", "visual_description": "...", "visual_style": "...", "transition": "none" }
  ]
}

Style rules:
- Use SHORT, punchy, active-voice sentences
- No jargon without immediate analogy
- English narration at ~140 words per minute
- Include ElevenLabs audio tags like [PAUSE 1s], [slowly], [whispers] for emotional beats
- Hook: "Right here, beneath/above [place], there's something most people never notice..."
- Tension: "And that's where things get absolutely insane."
- Pivot: "But then, someone came up with a solution nobody expected."
- Conclusion: "And that's exactly how [X] came to be."
- Output ONLY the JSON, no markdown code blocks"""

    user_msg = f"""Using the following research dossier, write a complete 6-minute documentary script in JSON format.

RESEARCH DOSSIER:
{research_doc}"""

    start = time.time()
    result = call_gemini(system, user_msg)
    elapsed = time.time() - start

    print(f" Done! ({elapsed:.1f}s, Model: {WORKING_MODEL})")
    save_output("02_script.json", result)
    return result


# --- Agent 3: Fact Checker ---
def run_fact_checker(script, research_doc):
    header("[STAGE 3] Fact Checker Agent")
    print(f"   Threshold: 95% pass rate required")
    print(f"   Running...", end="", flush=True)

    system = """You are the ArchVault Fact Checker Agent, a meticulous and skeptical auditor.

Instructions:
1. Extract ALL quantitative claims, dates, names, and engineering explanations from the script.
2. Cross-reference each against the research dossier AND your own knowledge.
3. If a claim is "partially true" or debated, flag it and suggest softer wording.

Your output MUST be this JSON format (no markdown code blocks):
{
  "total_claims": number,
  "passed": number,
  "failed": number,
  "uncertain": number,
  "pass_rate": float (0.0-1.0),
  "overall_verdict": "APPROVED" or "NEEDS_REVISION",
  "claims": [
    {
      "claim": "exact text from script",
      "verdict": "TRUE" or "FALSE" or "UNCERTAIN" or "PARTIALLY_TRUE",
      "confidence": "HIGH" or "MEDIUM" or "LOW",
      "source": "what source confirms/denies this",
      "suggested_fix": null or "suggested alternative text"
    }
  ],
  "summary": "Brief overall assessment of script accuracy"
}

Be THOROUGH. Check every number, every date, every name. Output ONLY JSON."""

    user_msg = f"""Fact-check the following documentary script against the original research dossier.

=== SCRIPT ===
{script}

=== ORIGINAL RESEARCH DOSSIER ===
{research_doc}"""

    start = time.time()
    result = call_gemini(system, user_msg)
    elapsed = time.time() - start

    print(f" Done! ({elapsed:.1f}s, Model: {WORKING_MODEL})")
    save_output("03_fact_check.json", result)
    return result


# --- Main Pipeline ---
def main():
    total_start = time.time()

    print()
    print("+" + "-"*68 + "+")
    print("|  ArchVault Pipeline Test - Research > Script > Fact Check          |")
    print("|  Using Gemini API (Google)                                        |")
    print("+" + "-"*68 + "+")
    print(f"\n  Topic: {TEST_TOPIC}")
    print(f"  Output: {OUTPUT_DIR}")

    # Stage 1
    research_doc = run_research(TEST_TOPIC)

    # Stage 2
    script = run_script_writer(research_doc)

    # Stage 3
    fact_check = run_fact_checker(script, research_doc)

    total_elapsed = time.time() - total_start

    # --- Results ---
    header("PIPELINE TEST RESULTS")
    print(f"   Total time: {total_elapsed:.1f}s")
    print(f"   Output files:")
    print(f"     01_research.json   - Research dossier")
    print(f"     02_script.json     - Script (2-Column, 7 segments)")
    print(f"     03_fact_check.json - Fact check report")
    print(f"   Output dir: {OUTPUT_DIR}")

    # Parse fact check
    try:
        fc_text = fact_check.strip()
        if fc_text.startswith("```"):
            fc_text = fc_text.split("```")[1]
            if fc_text.startswith("json"):
                fc_text = fc_text[4:]
        fc_data = json.loads(fc_text)
        pass_rate = fc_data.get("pass_rate", 0)
        verdict = fc_data.get("overall_verdict", "UNKNOWN")
        total = fc_data.get("total_claims", "?")
        passed = fc_data.get("passed", "?")
        failed = fc_data.get("failed", "?")
        uncertain = fc_data.get("uncertain", "?")

        print(f"\n   --- Fact Check Summary ---")
        print(f"   Total claims checked: {total}")
        print(f"   Passed: {passed}")
        print(f"   Failed: {failed}")
        print(f"   Uncertain: {uncertain}")
        if isinstance(pass_rate, (int, float)):
            print(f"   Pass rate: {pass_rate:.0%}")
        else:
            print(f"   Pass rate: {pass_rate}")
        status_icon = "[PASS]" if verdict == "APPROVED" else "[REVIEW]"
        print(f"   Verdict: {status_icon} {verdict}")
    except Exception as ex:
        print(f"\n   (Could not parse fact check results: {ex})")
        print(f"   Check the output file directly.")

    print(f"\n{'='*70}")
    print(f"  Pipeline test complete!")
    print(f"{'='*70}\n")


if __name__ == "__main__":
    main()
