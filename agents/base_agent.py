import os
import json
import urllib.request
import logging

logger = logging.getLogger(__name__)

class BaseAgent:
    def __init__(self, name: str):
        self.name = name
        self.api_key = "AIzaSyAsYi25Z-CY82nUdsG26mxJ1jh9yzNOffE"  # Dev key
        self.model = "gemini-2.5-flash"
        self.api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self.api_key}"

    async def call_llm(self, system_prompt: str, user_message: str, max_tokens: int = 4096) -> str:
        headers = {"Content-Type": "application/json"}
        payload = {
            "contents": [{"role": "user", "parts": [{"text": user_message}]}],
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.4},
        }
        
        # In a real async environment, we should use aiohttp, but using urllib for sync-in-async wrapper simplicity
        req = urllib.request.Request(self.api_url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                text = body["candidates"][0]["content"]["parts"][0]["text"]
                # Clean JSON markdown if present
                text = text.strip()
                if text.startswith("```"): text = text.split("```", 1)[1]
                if text.startswith("json"): text = text[4:]
                if text.endswith("```"): text = text[:-3]
                return text.strip()
        except Exception as e:
            logger.error(f"LLM Call failed in {self.name}: {e}")
            raise e
