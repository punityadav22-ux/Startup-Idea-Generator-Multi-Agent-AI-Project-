from crewai import Agent, Task, Crew
from schemas.startup_schema import StartupModel
from callbacks import a2a_message
import json

def run(message):
    content = message.get("content", {}).get("prompt", "")

    research_agent = Agent(
        role="Structured JSON Extractor",
        goal="Extract EXACT information from the user's narrative WITHOUT changing meaning.",
        backstory="You NEVER invent new startups. You ONLY extract exactly what is written by the user.",
        llm="openrouter/anthropic/claude-3-haiku",
        verbose=True,
        callbacks=[a2a_message]
    )

    json_task = Task(
        description=f"""
        
        Extract the startup information STRICTLY from the given narrative.
        DO NOT add, modify, shorten, or invent anything.

        Convert it into EXACT JSON matching this schema:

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

        RULES:
        - DO NOT CHANGE the startup topic.
        - DO NOT INVENT a new startup idea.
        - DO NOT SHORTEN content; extract full meaning.
        - Use EXACT wording from input where possible.
        - Output ONLY valid JSON.
        - No markdown.
        - No commentary.

        INPUT NARRATIVE:
        {content}

        """,
        expected_output="Valid JSON object following the StartupModel exactly.",
        agent=research_agent
    )

    crew = Crew(agents=[research_agent], tasks=[json_task])
    output = str(crew.kickoff()).strip()

    try:
        return {"ok": True, "pkg": json.loads(output)}
    except Exception:
        return {
            "ok": False,
            "raw": output,
            "error": "ResearchAgent produced invalid JSON"
        }
