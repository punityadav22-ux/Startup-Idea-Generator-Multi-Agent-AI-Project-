# agents/research_agent.py
import json
from llm import call_llm
from callbacks import a2a_message, log_event

def _extract_json_block(s: str):
    """Try to extract the first JSON object in string s (from first '{' to matching last '}')."""
    if not s or not isinstance(s, str):
        return None
    s = s.strip()
    # direct attempt first
    try:
        return json.loads(s)
    except Exception:
        pass

    # fallback: find first { and last } and attempt to parse substring(s)
    first = s.find('{')
    last = s.rfind('}')
    if first != -1 and last != -1 and last > first:
        candidate = s[first:last+1]
        try:
            return json.loads(candidate)
        except Exception:
            # try to be tolerant: remove trailing commas
            import re
            candidate2 = re.sub(r',\s*}', '}', candidate)
            candidate2 = re.sub(r',\s*\]', ']', candidate2)
            try:
                return json.loads(candidate2)
            except Exception:
                return None
    return None

def run(message):
    """
    Convert narrative text into structured JSON for StartupModel.
    Expects message to be a2a_message dict from IdeaAgent.
    """
    content = message.get("content", {}) if isinstance(message, dict) else {}
    narrative = content.get("prompt", "")

    if not narrative or not narrative.strip():
        return a2a_message("ResearchAgent", "VerifierAgent", "RESEARCH", {
            "ok": False,
            "error": "Empty narrative received",
            "raw": narrative
        })

    system_prompt = (
        "You are a strict JSON converter. Extract the required fields and output ONLY valid JSON. "
        "NO commentary, NO markdown, NO text outside the JSON object."
    )

    # Provide template so LLM knows exact field names
    user_prompt = f"""
Convert the following startup narrative into a JSON object with EXACT fields:

{{
  "name": "",
  "problem": "",
  "solution": "",
  "target_customers": [],
  "top_features": [],
  "market_opportunity": "",
  "business_model": "",
  "why_it_will_succeed": ""
}}

Narrative:
\"\"\"{narrative}\"\"\"

Return ONLY valid JSON.
"""

    try:
        text, raw = call_llm(system_prompt, user_prompt)
    except Exception as e:
        log_event("ResearchAgent", "llm_error", {"error": str(e)})
        return a2a_message("ResearchAgent", "VerifierAgent", "RESEARCH", {
            "ok": False,
            "error": str(e),
            "raw": ""
        })

    # Try direct parse
    pkg = None
    try:
        if isinstance(text, str):
            pkg = _extract_json_block(text)
    except Exception as e:
        pkg = None

    if pkg is not None:
        return a2a_message("ResearchAgent", "VerifierAgent", "RESEARCH", {
            "ok": True,
            "pkg": pkg,
            "raw": text
        })

    # failed to parse
    return a2a_message("ResearchAgent", "VerifierAgent", "RESEARCH", {
        "ok": False,
        "error": "Invalid JSON returned",
        "raw": text
    })
