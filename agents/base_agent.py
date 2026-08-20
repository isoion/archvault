import os
import json
import urllib.request
import logging
import asyncio
import time

logger = logging.getLogger(__name__)

class BaseAgent:
    def __init__(self, name: str):
        self.name = name
        self.api_key = "AIzaSyAsYi25Z-CY82nUdsG26mxJ1jh9yzNOffE"  # Dev key
        self.model = "gemini-2.5-flash"
        self.api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self.api_key}"

    def _sync_call(self, req):
        with urllib.request.urlopen(req, timeout=180) as resp:
            return resp.read().decode("utf-8")

    async def call_llm(self, system_prompt: str, user_message: str, max_tokens: int = 4096) -> str:
        headers = {"Content-Type": "application/json"}
        payload = {
            "contents": [{"role": "user", "parts": [{"text": user_message}]}],
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.4},
        }
        
        req = urllib.request.Request(self.api_url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
        
        retries = 3
        for attempt in range(retries):
            try:
                # Use to_thread to avoid blocking FastAPI's async event loop
                raw_response = await asyncio.to_thread(self._sync_call, req)
                body = json.loads(raw_response)
                text = body["candidates"][0]["content"]["parts"][0]["text"]
                
                # Clean JSON markdown if present
                text = text.strip()
                if text.startswith("```"): text = text.split("```", 1)[1]
                if text.startswith("json"): text = text[4:]
                if text.endswith("```"): text = text[:-3]
                return text.strip()
                
            except Exception as e:
                logger.warning(f"LLM Call failed in {self.name} (Attempt {attempt+1}/{retries}): {e}")
                if attempt == retries - 1:
                    logger.error(f"LLM Call ultimately failed in {self.name}: {e}")
                    raise e
                await asyncio.sleep(2) # Backoff before retry
