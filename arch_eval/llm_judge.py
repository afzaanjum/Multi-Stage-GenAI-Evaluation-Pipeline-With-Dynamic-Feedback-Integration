import os
import json
import requests
import re
from typing import Dict, Tuple

# ── Set your Groq API key ─────────────────────────────────────────────────────
# Get free key at: https://console.groq.com
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Groq free models (no quota issues, very fast)
GROQ_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "mixtral-8x7b-32768",
]

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

LAST_SOURCE = "unknown"

SYSTEM_PROMPT = """You are a senior software architect.
Return ONLY valid JSON. No explanation. No markdown. No code fences. No extra text.

Required format:
{
  "services": ["ServiceA", "ServiceB", "ServiceC"],
  "dependencies": [{"service": "ServiceA", "depends_on": "ServiceB"}],
  "communication": "REST",
  "description": "one line description"
}

Rules:
- services: flat list of strings
- dependencies: both service and depends_on must exist in services list
- communication: REST, gRPC, or Event-driven
- generate 6-10 realistic services
"""


def generate_system_architecture(query: str) -> Tuple[Dict, list, Dict]:
    global LAST_SOURCE

    if not GROQ_API_KEY:
        print("[LLM] No GROQ_API_KEY set — using mock")
        LAST_SOURCE = "mock (no key)"
        return _mock_architecture(query), [], {"total": 75, "graph_score": 70, "rule_score": 80}

    last_error = None
    for model in GROQ_MODELS:
        try:
            print(f"[LLM] Trying Groq/{model}...")
            raw = _call_groq(model, query)
            arch = _parse_architecture(raw)
            LAST_SOURCE = f"groq ({model})"
            print(f"[LLM] SUCCESS with {model}")
            return arch, [], {"total": 100, "graph_score": 100, "rule_score": 100}
        except Exception as e:
            print(f"[LLM] {model} failed: {e}")
            last_error = str(e)
            continue

    LAST_SOURCE = "mock"
    print(f"[LLM] All Groq models failed ({last_error}) — using mock")
    return _mock_architecture(query), [], {"total": 75, "graph_score": 70, "rule_score": 80}


def _call_groq(model: str, query: str) -> str:
    response = requests.post(
        GROQ_URL,
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user",   "content": f"Generate architecture for: {query}"}
            ],
            "temperature": 0.3,
            "max_tokens": 2048,
        },
        timeout=30
    )

    if response.status_code == 401:
        raise Exception("Invalid Groq API key (401)")
    if response.status_code == 429:
        raise Exception("Groq rate limited (429) — try again in a moment")
    if response.status_code != 200:
        raise Exception(f"HTTP {response.status_code}: {response.text[:200]}")

    try:
        return response.json()["choices"][0]["message"]["content"].strip()
    except Exception:
        raise Exception(f"Bad response: {str(response.json())[:200]}")


def _parse_architecture(raw: str) -> Dict:
    text = raw.strip()
    text = re.sub(r'^```(?:json)?\s*', '', text)
    text = re.sub(r'\s*```$', '', text)
    text = text.strip()

    try:
        arch = json.loads(text)
    except Exception:
        m = re.search(r'\{.*\}', text, re.DOTALL)
        if m:
            arch = json.loads(m.group())
        else:
            raise Exception(f"Cannot parse JSON: {text[:200]}")

    if "services" not in arch:
        raise Exception("No 'services' key in response")

    arch.setdefault("dependencies", [])
    arch.setdefault("communication", "REST")
    arch.setdefault("description", "")

    if arch["services"] and isinstance(arch["services"][0], dict):
        arch["services"] = [s.get("name", str(s)) for s in arch["services"]]

    return arch


def _mock_architecture(query: str) -> Dict:
    q = query.lower()
    if any(k in q for k in ["ecommerce", "e-commerce", "shop", "order", "payment"]):
        return {
            "services": ["APIGateway","AuthService","UserService","ProductService",
                         "OrderService","PaymentService","InventoryService","NotificationService"],
            "dependencies": [
                {"service":"APIGateway",       "depends_on":"AuthService"},
                {"service":"APIGateway",       "depends_on":"ProductService"},
                {"service":"APIGateway",       "depends_on":"OrderService"},
                {"service":"AuthService",      "depends_on":"UserService"},
                {"service":"OrderService",     "depends_on":"PaymentService"},
                {"service":"OrderService",     "depends_on":"InventoryService"},
                {"service":"PaymentService",   "depends_on":"NotificationService"},
                {"service":"InventoryService", "depends_on":"NotificationService"},
            ],
            "communication": "REST",
            "description": "E-commerce mock architecture."
        }
    return {
        "services": ["APIGateway","AuthService","CoreService","DataService","NotificationService"],
        "dependencies": [
            {"service":"APIGateway",  "depends_on":"AuthService"},
            {"service":"APIGateway",  "depends_on":"CoreService"},
            {"service":"CoreService", "depends_on":"DataService"},
            {"service":"CoreService", "depends_on":"NotificationService"},
        ],
        "communication": "REST",
        "description": f"Mock architecture for: {query[:60]}"
    }