from google.adk import Agent
from callbacks import a2a_message

REQUIRED_FIELDS = [
    "name",
    "problem",
    "solution",
    "target_customers",
    "top_features",
    "market_opportunity",
    "business_model",
    "why_it_will_succeed",
]

class JSONVerifierAgent(Agent):
    def run(self, message):
        content = message.get("content", {})
        ok = content.get("ok", False)
        pkg = content.get("pkg")

        # If ResearchAgent failed
        if not ok or pkg is None:
            return a2a_message(
                sender="VerifierAgent",
                receiver="FormatterAgent",
                mtype="VERIFY",
                content={
                    "ok": False,
                    "issues": ["ResearchAgent did not return valid JSON"],
                    "raw": message.get("raw", "")
                }
            )

        # Check missing fields
        missing = [f for f in REQUIRED_FIELDS if f not in pkg]

        if missing:
            return a2a_message(
                sender="VerifierAgent",
                receiver="FormatterAgent",
                mtype="VERIFY",
                content={
                    "ok": False,
                    "issues": [f"Missing fields: {missing}"],
                    "raw": pkg
                }
            )

        # 🎉 If everything is correct:
        return a2a_message(
            sender="VerifierAgent",
            receiver="FormatterAgent",
            mtype="VERIFY",
            content={
                "ok": True,
                "pkg": pkg
            }
        )

verifier_agent = JSONVerifierAgent(name="VerifierAgent_ADK")
