# agents/idea_agent.py
print(">>> LOADED:", __file__)
from callbacks import a2a_message
from llm import call_llm

print(">>> LOADED IdeaAgent:", __file__)

def run(message):
    """
    message: either a plain string (niche) or a dict containing "niche"
    returns: a2a_message dict
    """
    niche = message if isinstance(message, str) else message.get("niche", "")
    niche = (niche or "").strip()

    if not niche:
        return a2a_message("IdeaAgent", "ResearchAgent", "IDEA", {
            "prompt": "[ERROR] No niche provided."
        })

    system_prompt = "You are a senior startup strategist. Write a detailed startup narrative."
    user_prompt = f"""
Generate a detailed startup narrative for the niche:

{niche}

Include:
- Startup name
- 250+ word problem statement
- 250+ word solution statement
- Target customers (4-6 groups)
- Top features (6-10 items)
- Business model
- Why this will succeed (200+ words)
- Market opportunity (200+ words)

Write long, professional paragraphs (no JSON or lists). Return plain text.
"""

    try:
        text, raw = call_llm(system_prompt, user_prompt)
        narrative = text if isinstance(text, str) else str(text)
    except Exception as e:
        narrative = f"[LLM ERROR] {str(e)}"

    return a2a_message("IdeaAgent", "ResearchAgent", "IDEA", {
        "prompt": narrative
    })
