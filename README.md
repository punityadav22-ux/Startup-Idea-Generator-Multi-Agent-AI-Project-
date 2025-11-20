# Startup Idea Generator Crew — PRO FINAL (Automatic Blocking + SerpAPI)

This package includes:
- Automatic hallucination blocking (VerifierAgent)
- SerpAPI-based ResearchAgent
- Context sharing and A2A messages
- Pydantic structured output (JSON + Markdown)
- Logging (logs/agent.log)
- PPT generation (python-pptx)

Setup (Windows):
1. python -m venv venv
2. .\venv\Scripts\activate
3. pip install -r requirements.txt
4. copy .env.example .env and fill keys (OPENAI_API_KEY, SERPAPI_KEY)
5. python -m streamlit run main.py

Notes:
- The verifier blocks PPT generation if hallucinations are detected.
- Logs are saved to logs/agent.log for monitoring and grading.