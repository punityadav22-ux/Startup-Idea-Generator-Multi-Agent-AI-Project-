# main.py
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import json

# -----------------------------
# Import Hybrid AI Agents
# -----------------------------

# 1. IdeaAgent (your original agent)
from agents.idea_agent import run as idea_run

# 2. CrewAI ResearchAgent
from agents.research_agent_crewai import run as research_run

# 3. ADK VerifierAgent
from agents.verifier_agent_adk import verifier_agent

# 4. FormatterAgent
from agents.formatter_agent import run as format_run

# 5. PPTAgent
from agents.ppt_agent import run as ppt_run


# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="AI Startup Pitch Deck Generator", layout="wide")
st.title("🚀 AI Startup Pitch Deck Generator")


# -----------------------------
# User Input
# -----------------------------
niche = st.text_input("Enter a startup niche:", "")

if st.button("Generate Startup PPT"):

    if not niche.strip():
        st.error("Please enter a niche first.")
        st.stop()

    # -----------------------------
    # Step 1 — IdeaAgent
    # -----------------------------
    st.subheader("Step 1 — IdeaAgent generating base narrative...")
    msg1 = idea_run(niche)
    st.json(msg1)

    # -----------------------------
    # Step 2 — ResearchAgent (CrewAI)
    # -----------------------------
    st.subheader("Step 2 — ResearchAgent (CrewAI) converting into structured JSON...")
    msg2 = research_run(msg1)
    st.json(msg2)

    # -----------------------------
    # STEP 3 — FIXED VerifierAgent input
    # -----------------------------
    st.subheader("Step 3 — VerifierAgent (ADK) checking quality & hallucinations...")

    # Parse msg2 into JSON if needed
    parsed_json = None

    if isinstance(msg2, dict):
        parsed_json = msg2
    else:
        try:
            parsed_json = json.loads(msg2)
        except Exception:
            parsed_json = None

    # Build the payload VerifierAgent expects
    msg3_input = {
        "ok": parsed_json is not None,
        "pkg": parsed_json,
        "raw": msg2
    }

    msg3 = verifier_agent.run(msg3_input)
    st.json(msg3)

    # -----------------------------
    # Step 4 — FormatterAgent
    # -----------------------------
    st.subheader("Step 4 — FormatterAgent validating JSON & preparing table...")
    msg4 = format_run(msg3)
    st.json(msg4)

    # -----------------------------
    # Step 5 — PPTAgent
    # -----------------------------
    st.subheader("Step 5 — PPTAgent creating pitch deck...")

    result = ppt_run(msg4)

    # Some versions return (msg, filepath)
    if isinstance(result, tuple):
        msg5, filepath = result
    else:
        msg5 = result
        filepath = msg5.get("content", {}).get("ppt_path")

    st.json(msg5)

    # If successful, show download button
    if msg5.get("content", {}).get("ok", False) and filepath:
        st.success("✅ PPT successfully generated!")
        st.write("Download your PPT:")

        with open(filepath, "rb") as f:
            st.download_button(
                label="📥 Download Pitch Deck",
                data=f,
                file_name=filepath.split("/")[-1],
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
            )
    else:
        st.error("❌ PPT generation failed. Check logs above.")
