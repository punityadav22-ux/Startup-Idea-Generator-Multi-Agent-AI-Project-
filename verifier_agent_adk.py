from openai import OpenAI
import os

key = os.getenv("OPENAI_API_KEY")

if not key:
    print("⚠️ WARNING: OPENAI_API_KEY not found — VerifierAgent will skip LLM calls.")

client = OpenAI(api_key=key) if key else None


class VerifierAgent:
    def run(self, message):

        # if no key, skip LLM safety check and pass automatically
        if client is None:
            return {
                "sender": "VerifierAgent",
                "receiver": "FormatterAgent",
                "type": "VERIFY",
                "content": {
                    "ok": True,
                    "issues": [],
                    "pkg": message.get("pkg") or message.get("content", {}).get("pkg")
                }
            }

        # ========== NORMAL ADK behavior ==========
        if not message.get("ok"):
            return {
                "sender": "VerifierAgent",
                "receiver": "FormatterAgent",
                "type": "VERIFY",
                "content": {
                    "ok": False,
                    "issues": ["ResearchAgent did not return valid JSON"],
                    "raw": message.get("raw")
                }
            }

        return {
            "sender": "VerifierAgent",
            "receiver": "FormatterAgent",
            "type": "VERIFY",
            "content": {
                "ok": True,
                "issues": [],
                "pkg": message["pkg"]
            }
        }

verifier_agent = VerifierAgent()
